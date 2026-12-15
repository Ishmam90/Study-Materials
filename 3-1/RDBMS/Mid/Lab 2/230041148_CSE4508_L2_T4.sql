--seed : 333441

--Task 4
DELETE FROM fee_payment
WHERE  payment_id = (SELECT payment_id FROM fee_payment
                     ORDER BY paid_on DESC, payment_id DESC
                     LIMIT 1)
RETURNING *;

SELECT count(*) AS remaining FROM fee_payment;