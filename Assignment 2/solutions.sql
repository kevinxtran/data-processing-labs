-- Query 1
CREATE TABLE query1(name, moviecount) AS
SELECT genres.name, count(genres.name)
FROM hasagenre
JOIN genres USING (genreid)
GROUP BY name;

-- Query 2
CREATE TABLE query2(name, rating) AS
SELECT genres.name, avg(ratings.rating)
FROM movies
JOIN hasagenre USING (movieid)
JOIN ratings USING (movieid)
JOIN genres USING (genreid)
GROUP BY name;

-- Query 3
CREATE TABLE query3(title, CountOfRatings) AS
SELECT movies.title, count(rating)
FROM ratings
JOIN movies USING (movieid)
GROUP BY movies.title
HAVING COUNT(*) >= 10;

-- Query 4
CREATE TABLE query4(movieid, title) AS
SELECT movieid, title
FROM movies
JOIN hasagenre USING (movieid)
JOIN genres USING (genreid)
WHERE genres.name = 'Comedy'
GROUP BY movieid;

-- Query 5
CREATE TABLE query5(title, average) AS
SELECT movies.title, avg(rating)
FROM ratings
	JOIN movies USING (movieid)
GROUP BY movies.title;

-- Query 6
CREATE TABLE query6(average) AS
SELECT avg(rating)
FROM movies
	JOIN ratings USING (movieid)
	JOIN hasagenre USING (movieid)
	JOIN genres USING (genreid)
WHERE genres.name = 'Comedy';

-- Query 7
CREATE TABLE query7(average) AS
SELECT avg(rating)
FROM ratings
        JOIN (SELECT movieid
			  FROM movies
					JOIN hasagenre USING (movieid)
					JOIN genres USING (genreid)
			  WHERE genres.name IN ('Romance', 'Comedy')
			  GROUP BY movies.movieid
			  HAVING COUNT(1) = 2) Y
		USING (movieid);

-- Query 8
CREATE TABLE query8(average) AS
SELECT avg(rating) as average
FROM ratings
         JOIN (SELECT movieid
			   FROM movies
					JOIN hasagenre USING (movieid)
					JOIN genres USING (genreid)
			   WHERE genres.name IN ('Romance', 'Comedy')
			   GROUP BY movies.movieid
			   HAVING ARRAY_AGG(genres.name) = '{Romance}') Y
     USING (movieid);


-- Query 9
CREATE TABLE query9(movieid, rating) AS 
SELECT movieid, rating
FROM ratings
WHERE userid = :v1;

CREATE VIEW AvgT AS
SELECT movieid, AVG(rating) AS rating
FROM ratings
GROUP BY movieid;

CREATE VIEW similarities AS 
SELECT m1.movieid AS mi1, m2.movieid AS mi2, (1-ABS(m1.rating - m2.rating)/5) AS similar
FROM AvgT m1, AvgT m2
WHERE m1.movieid <> m2.movieid;

CREATE TABLE recommendation AS
SELECT movies.title
FROM (SELECT movie2 i, similar, r1.rating
      FROM similarities s
               JOIN ratings r1 ON s.mi1 = r1.movieid AND userid = :v1
               LEFT JOIN (SELECT movieid FROM ratings WHERE userid = :v1) r2 ON (s.movie2 = r2.movieid)
      WHERE r2.movieid ISNULL
     ) X
         JOIN movies ON (i = movieid)
GROUP BY movies.movieid, movies.title
HAVING (sum(X.similar * X.rating)/sum(X.similar)) > 3.9
ORDER BY movies.title;