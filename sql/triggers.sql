CREATE OR REPLACE FUNCTION refresh_invoice_status(p_invoice_id INTEGER)
RETURNS void LANGUAGE plpgsql AS $$
DECLARE
    v_total NUMERIC(10,2);
    v_paid NUMERIC (10,2);
BEGIN
    SELECT COALESCE(SUM(amount), 0) INTO v_total
    FROM InvoiceLineItem
    WHERE invoice_id = p_invoice_id;

    SELECT COALESCE(SUM(amount), 0) INTO v_paid
    FROM Payment
    WHERE invoice_id = p_invoice_id AND status = 'Completed';

    UPDATE Invoice
        SET invoice_status = CASE
            WHEN invoice_status = 'Cancelled' THEN 'Cancelled'
            WHEN v_paid >= v_total AND v_total > 0 THEN 'Paid'
            WHEN v_paid > 0 THEN 'Partially Paid'
            WHEN due_date < CURRENT_DATE THEN 'Overdue'
            ELSE 'Unpaid'
        END
    WHERE invoice_id = p_invoice_id;
END;
$$;

CREATE OR REPLACE FUNCTION trg_payment_status()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF TG_OP = 'DELETE' THEN
       PERFORM refresh_invoice_status(OLD.invoice_id);
    ELSE
        IF TG_OP = 'UPDATE' AND OLD.invoice_id IS DISTINCT FROM NEW.invoice_id THEN
           PERFORM refresh_invoice_status(OLD.invoice_id);
        END IF;
    PERFORM refresh_invoice_status(NEW.invoice_id);
    END IF;
    RETURN NULL;
END;
$$;

DROP TRIGGER IF EXISTS trg_payment_status ON Payment;
CREATE TRIGGER trg_payment_status
AFTER INSERT OR UPDATE OR DELETE ON Payment
FOR EACH ROW EXECUTE FUNCTION trg_payment_status();

DROP TRIGGER IF EXISTS trg_payment_status ON InvoiceLineItem;
DROP TRIGGER IF EXISTS trg_line_item_status ON InvoiceLineItem;
CREATE TRIGGER trg_line_item_status
AFTER INSERT OR UPDATE OR DELETE ON InvoiceLineItem
FOR EACH ROW EXECUTE FUNCTION trg_payment_status();
