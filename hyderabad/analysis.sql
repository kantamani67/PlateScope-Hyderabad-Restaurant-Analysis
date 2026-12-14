-- name: budget
SELECT * FROM listings WHERE rupees<=200 AND minutes<=30 AND rating>=4
ORDER BY rating DESC, minutes, rupees, listing;

-- name: cuisine
WITH exploded AS (
 SELECT DISTINCT listing,trim(unnest(string_split(cuisines,','))) cuisine, rating, minutes, rupees FROM listings
)
SELECT cuisine,count(*) listings,round(avg(rating),2) mean_rating,median(minutes) median_minutes,
median(rupees) median_price,countif(rupees<=200 AND minutes<=30 AND rating>=4) qualifying
FROM exploded GROUP BY cuisine ORDER BY listings DESC,cuisine;

-- name: price
SELECT rupees,count(*) listings,median(minutes) median_minutes,round(avg(rating),2) mean_rating,
countif(rating>=4) rated_four FROM listings GROUP BY rupees ORDER BY rupees;
