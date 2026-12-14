-- name: overview
SELECT count(*) listings, count(distinct country) countries, count(distinct city) cities,
 count(rating) rated, round(avg(rating::decimal(3,1)),3) mean_rating,
 round(100*avg(delivery::int),2) delivery_pct FROM restaurants;

-- name: markets
SELECT country, city, count(*) listings, count(rating) rated,
 round(avg(rating::decimal(3,1)),3) mean_rating FROM restaurants
 GROUP BY country, city ORDER BY listings DESC, country, city;

-- name: cuisines
WITH expanded AS (
 SELECT DISTINCT id, trim(unnest(string_split(cuisines, ','))) cuisine, rating FROM restaurants
)
SELECT cuisine, count(*) listings, count(rating) rated, round(avg(rating::decimal(3,1)),3) mean_rating
 FROM expanded WHERE cuisine <> 'Unknown' GROUP BY cuisine ORDER BY listings DESC, cuisine;

-- name: price
SELECT city, tier, count(*) listings, count(rating) rated,
 round(avg(rating::decimal(3,1)),3) mean_rating, countif(rating>=4) highly_rated,
 round(100*countif(rating>=4)/nullif(count(rating),0),2) high_pct
 FROM restaurants WHERE country='India' GROUP BY city,tier ORDER BY city,tier;

-- name: services
SELECT city, delivery, booking, count(*) listings, count(rating) rated,
 round(avg(rating::decimal(3,1)),3) mean_rating FROM restaurants
 GROUP BY city, delivery, booking ORDER BY listings DESC, city, delivery, booking;

-- name: shortlist
SELECT id, name, locality, cost, rating, votes FROM restaurants
 WHERE city='New Delhi' AND country='India' AND rating>=4 AND votes>=100 AND cost BETWEEN 1 AND 500
 ORDER BY rating DESC, votes DESC, id;
