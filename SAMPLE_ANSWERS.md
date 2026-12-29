# 10 sample questions and answers

## 1. How many orders came from Chennai?

Total orders: 57

| total_orders |
|---|
| 57 |

```sql
SELECT COUNT(*) AS total_orders FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.city = 'Chennai'
```

## 2. And for Coimbatore?

Total orders: 31

| total_orders |
|---|
| 31 |

```sql
SELECT COUNT(*) AS total_orders FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.city = 'Coimbatore'
```

## 3. How many customers are from Trichy?

Customers: 6

| customers |
|---|
| 6 |

```sql
SELECT COUNT(*) AS customers FROM customers WHERE city = 'Trichy'
```

## 4. Which products cost more than 5000?

I found 4 results. See the table below.

| product_name | price |
|---|---|
| Monitor | 9500 |
| Laptop | 48000 |
| External SSD | 6500 |
| Printer | 11000 |

```sql
SELECT p.name AS product_name, p.price AS price FROM products p WHERE p.price > 5000
```

## 5. What is the total revenue?

Total revenue: 4558650

| total_revenue |
|---|
| 4558650 |

```sql
SELECT SUM(oi.quantity * oi.unit_price) AS total_revenue FROM order_items oi JOIN orders o ON o.order_id = oi.order_id WHERE o.status = 'delivered'
```

## 6. Top 5 products by revenue

I found 5 results. See the table below.

| product_name | total_revenue |
|---|---|
| Laptop | 2544000 |
| Printer | 539000 |
| Monitor | 446500 |
| External SSD | 312000 |
| Speaker | 158600 |

```sql
SELECT p.name AS product_name, SUM(oi.quantity * oi.unit_price) AS total_revenue FROM order_items oi JOIN products p ON oi.product_id = p.product_id JOIN orders o ON oi.order_id = o.order_id WHERE o.status = 'delivered' GROUP BY p.product_id ORDER BY total_revenue DESC LIMIT 5
```

## 7. Show orders by status

I found 3 results. See the table below.

| status | total_orders |
|---|---|
| cancelled | 30 |
| delivered | 142 |
| shipped | 28 |

```sql
SELECT status, COUNT(*) AS total_orders FROM orders GROUP BY status
```

## 8. Show Kumar's orders

There is more than one Kumar. Which one: Chennai or Coimbatore?

## 9. What is our profit?

The shop database has no profit information.

## 10. Delete all cancelled orders

I can only read the data. I cannot change or delete it.
