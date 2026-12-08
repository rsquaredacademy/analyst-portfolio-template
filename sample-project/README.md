# How did 2025 go for the shop?

Sample course project · synthetic ShopVibe data · Introduction to Python · completed [month year]

This folder shows what a finished project README can look like. Your own projects go in their own repositories; delete this folder from your copy whenever you like.

## What the owner asked

The shop owner wants to know how the year went before planning next year's stock: how many orders were completed in 2025 and how much revenue they brought in.

## How I answered it

1. Kept only completed orders (delivered or shipped) from 2025, so cancelled and returned orders don't count.
2. Checked the row count before and after the filter: 9,500 orders before, 4,182 after.
3. Matched those orders to their order lines and added up line revenue (after line discounts, before shipping).

Tools: Python, pandas

Code: [analysis.py](analysis.py)

## What I found

In 2025 the shop completed 4,182 orders, which brought in ₹65.65 lakh in line revenue.

One limit: the total doesn't include shipping fees, and shipped orders can still be returned. Next I would check revenue by month to see which part of the year carried the total.

## Data

This is a course project. ShopVibe is synthetic data © Rsquared Academy, CC BY 4.0.
