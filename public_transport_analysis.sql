/* Public Transportation Analysis - SQL Server (T-SQL)
   Assumptions: trips table has trip_id, route_id, vehicle_id, payment_id,
   passengers, revenue, trip_date; routes has route_id, route_name;
   payments has payment_id, payment_type.
   Adjust names if your database schema differs.
*/

-- 1. Total revenue
SELECT SUM(revenue) AS total_revenue
FROM trips;

-- 2. Total passengers
SELECT SUM(passengers) AS total_passengers
FROM trips;

-- 3. Total trips
SELECT COUNT(*) AS total_trips
FROM trips;

-- 4. Revenue by route
SELECT r.route_name, SUM(t.revenue) AS total_revenue
FROM trips AS t
JOIN routes AS r ON t.route_id = r.route_id
GROUP BY r.route_name
ORDER BY total_revenue DESC;

-- 5. Passenger counts by vehicle
SELECT vehicle_id, SUM(passengers) AS total_passengers
FROM trips
GROUP BY vehicle_id
ORDER BY total_passengers DESC;

-- 6. Trips by payment method
SELECT p.payment_type, COUNT(*) AS total_trips
FROM trips AS t
JOIN payments AS p ON t.payment_id = p.payment_id
GROUP BY p.payment_type
ORDER BY total_trips DESC;

-- 7. Passengers by payment method
SELECT p.payment_type, SUM(t.passengers) AS total_passengers
FROM trips AS t
JOIN payments AS p ON t.payment_id = p.payment_id
GROUP BY p.payment_type
ORDER BY total_passengers DESC;

-- 8. Trips with more than 100 passengers
SELECT trip_id, route_id, passengers, revenue
FROM trips
WHERE passengers > 100
ORDER BY passengers DESC;

-- 9. Trips by hour (SQL Server)
SELECT DATEPART(HOUR, trip_date) AS trip_hour, COUNT(*) AS total_trips
FROM trips
GROUP BY DATEPART(HOUR, trip_date)
ORDER BY trip_hour;

-- 10. Trips grouped into time-of-day periods (SQL Server)
SELECT
    CASE
        WHEN DATEPART(HOUR, trip_date) BETWEEN 6 AND 11 THEN 'Morning'
        WHEN DATEPART(HOUR, trip_date) BETWEEN 12 AND 17 THEN 'Afternoon'
        WHEN DATEPART(HOUR, trip_date) BETWEEN 18 AND 21 THEN 'Evening'
        ELSE 'Night'
    END AS time_period,
    COUNT(*) AS total_trips,
    SUM(passengers) AS total_passengers,
    SUM(revenue) AS total_revenue
FROM trips
GROUP BY CASE
        WHEN DATEPART(HOUR, trip_date) BETWEEN 6 AND 11 THEN 'Morning'
        WHEN DATEPART(HOUR, trip_date) BETWEEN 12 AND 17 THEN 'Afternoon'
        WHEN DATEPART(HOUR, trip_date) BETWEEN 18 AND 21 THEN 'Evening'
        ELSE 'Night'
    END
ORDER BY total_trips DESC;

-- 11. Monthly revenue (SQL Server)
SELECT YEAR(trip_date) AS trip_year, MONTH(trip_date) AS trip_month,
       SUM(revenue) AS total_revenue
FROM trips
GROUP BY YEAR(trip_date), MONTH(trip_date)
ORDER BY trip_year, trip_month;

-- 12. Route trip counts and passenger totals
SELECT r.route_name, COUNT(*) AS total_trips,
       SUM(t.passengers) AS total_passengers,
       SUM(t.revenue) AS total_revenue
FROM trips AS t
JOIN routes AS r ON t.route_id = r.route_id
GROUP BY r.route_name
ORDER BY total_trips DESC;
