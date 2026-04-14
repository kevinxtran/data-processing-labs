# Data Processing Labs

Data processing labs covering SQL, database partitioning, query processing, and NoSQL data access.

## Overview

This work covers several data-processing patterns using SQL, Python, PostgreSQL, and UnQLite. The repo moves from relational schema creation and movie-database queries into database fragmentation, query processing across partitions, and NoSQL lookups with location-based filtering.

The work is organized as separate assignments and a project rather than a single unified application. Some parts focus on query design, while others are more implementation-heavy and centered on data access or partition logic.

## Contents

- `Assignment 1`
  - SQL schema creation for a movie recommendation database using the provided relational dataset.
- `Assignment 2`
  - SQL query work on the movie dataset, including aggregate queries and recommendation-oriented logic.
- `Assignment 3`
  - Python and PostgreSQL work for ratings-table loading, range partitioning, and round-robin partitioning with the MovieLens dataset.
- `Assignment 4`
  - Query-processing functions for point and range queries across partitioned ratings tables.
- `Project 1`
  - NoSQL business lookup work using UnQLite, city-based filtering, and distance-based category search.

## Review

- Overview PDFs in each assignment and in `Project 1` outline the core work: schema design, SQL querying, partitioning, query processing, and NoSQL lookup tasks.
- `solution.sql` and `solutions.sql` demonstrate the core SQL work in Assignments 1 and 2.
- `Interface.py` in Assignments 3 and 4 contains the main partitioning and query-processing logic.
- `Assignment 3` was developed against the larger MovieLens dataset from GroupLens (`http://files.grouplens.org/datasets/movielens/ml-10m.zip`), and the raw data files are kept local rather than tracked in the repo.
- `Project1-NoSQL.py` holds the core NoSQL lookup and distance-calculation workflow for the final included project.

## Context

CSE 511 - Data Processing at Scale (ASU)

The repository contains Assignments 1 through 4 and Project 1 from an ASU data processing course. `Project 2` is being kept separate for the later `spark-hotspot-analysis` repo, where the Spark hotspot analysis project can stand on its own. The largest MovieLens files used for Assignment 3 are also kept local, with the source dataset referenced from GroupLens, so the repo stays publishable.
