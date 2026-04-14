--users
CREATE TABLE users
(
  userid integer PRIMARY KEY,
  name text NOT NULL
);

--genres
CREATE TABLE genres
(
  genreid integer PRIMARY KEY,
  name text UNIQUE NOT NULL
);

--movies
CREATE TABLE movies
(
  movieid integer PRIMARY KEY,
  title text NOT NULL
);

--taginfo
CREATE TABLE taginfo
(
  tagid integer PRIMARY KEY,
  content text UNIQUE NOT NULL
);

--has a genre
CREATE TABLE hasagenre
(
  movieid integer NOT NULL,
  genreid integer NOT NULL,
  FOREIGN KEY(movieid) REFERENCES movies(movieid),
  FOREIGN KEY(genreid) REFERENCES genres(genreid),
  PRIMARY KEY(movieid, genreid)
);

--ratings
CREATE TABLE ratings
(
  userid integer NOT NULL,
  movieid integer NOT NULL,
  rating numeric CHECK (rating >= 0 AND rating <= 5),
  timestamp bigint NOT NULL,
  PRIMARY KEY(userid, movieid),
  FOREIGN KEY(userid) REFERENCES users(userid),
  FOREIGN KEY(movieid) REFERENCES movies(movieid)
);

--tags
CREATE TABLE tags
(
  userid integer NOT NULL,
  movieid integer NOT NULL,
  tagid integer NOT NULL,
  timestamp bigint NOT NULL,
  FOREIGN KEY(userid) REFERENCES users(userid),
  FOREIGN KEY(movieid) REFERENCES movies(movieid),
  FOREIGN KEY(tagid) REFERENCES taginfo(tagid),
  PRIMARY KEY(userid, movieid, tagid)
);