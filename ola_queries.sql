use ola_project

--Q1. Retrieve all successful bookings
select * 
from ola_cleaned_data
where booking_status='Success';
-- Explanation: This query retrieves all rides that were completed successfully by filtering records where the booking status is marked as completed.

-- Q2. 2. Find the average ride distance for each vehicle type:
select vehicle_type, avg(ride_distance) as Avg_distance 
from ola_cleaned_data
group by vehicle_type;
-- Explanation: This query calculates the average ride distance for each type of vehicle by grouping the data based on vehicle typ

-- Q3. Get the total number of cancelled rides by customers:
select *
from ola_cleaned_data
where canceled_rides_by_customer !='nan';
-- Explanation: This query counts the total number of rides that were cancelled by customers by checking where the customer cancellation column is not null

-- Q4. List the top 5 customers who booked the highest number of rides:
select top 5 customer_id,count(booking_id) as total_rides
from ola_cleaned_data
group by customer_id
ORDER BY total_rides DESC;
-- Explanation: This query identifies the top 5 customers based on the number of rides booked, highlighting the most active users.

-- Q5. Get the number of rides cancelled by drivers due to personal and car-related issues:
SELECT COUNT(*) as cancelled_rides_Drivers
from ola_cleaned_data 
WHERE canceled_rides_by_driver ='Personal & Car related issue';
-- Explanation: This query calculates the number of rides cancelled by drivers due to personal or car-related reasons, helping identify operational issues.

-- Q6. Find the maximum and minimum driver ratings for Prime Sedan bookings:
select max(driver_ratings) AS max_driver_rating, min(driver_ratings) AS min_driver_rating
from ola_cleaned_data
where vehicle_type = 'Prime Sedan';
-- Explanation: This query finds the highest and lowest driver ratings for rides booked under the Prime Sedan vehicle type.

-- Q7. Retrieve all rides where payment was made using UPI:
select *
from ola_cleaned_data
where payment_method = 'UPI';
-- Explanation: This query retrieves all ride records where the payment method used by the customer is UPI

-- Q8. Find the average customer rating per vehicle type:
SELECT 
    vehicle_type,avg(customer_rating) AS avg_customer_rating
from ola_cleaned_data
group by vehicle_type;

-- Explanation: This query calculates the average customer rating for each vehicle type by grouping the data based on vehicle type.

-- Q9. Calculate the total booking value of rides completed successfully:
select 
    SUM(booking_value) AS total_booking_value
from dbo.ola_cleaned_data
where booking_status='Success';

-- Explanation: This query calculates the total revenue generated from rides that were completed successfully.

-- Q10. List all incomplete rides along with the reason
SELECT booking_id, incomplete_rides_reason
from dbo.ola_cleaned_data
where incomplete_rides = 1;

-- Explanation: This query retrieves all rides that were marked as incomplete along with the reason for incompletion.