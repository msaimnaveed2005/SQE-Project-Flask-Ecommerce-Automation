## 🐱‍🏍✨Flask E-commerce Application with Gunicorn✨🐱‍🏍

[![Tests on main](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/msaimnaveed2005/SQE-Project-Flask-Ecommerce-Automation/actions/workflows/tests.yml)

🐍Python Project🐍

📌Customers can sign in or sign up
📌Customers can reset their passwords
📌Customers can search for goods
📌Add them to their cart
📌Payment Gateway Functionality
📌Admins can regulate shop products e.g stock level
📌Admins can change order status


OVERVIEW

This Docker image packages a Flask-based e-commerce application, optimized for production use with Gunicorn. The lightweight python:3.8-slim base image ensures efficient and quick deployment.

FEATURES

Flask Framework: Robust and scalable web application built with Flask.
Gunicorn Server: High-performance WSGI server for running Python web applications.
Efficient: Slim Python base image minimizes overhead.

HOW TO USE 

docker pull monish247/ecommerce_python_image:latest   

docker run -itd -p 8034:80 monish247/ecommerce_python_image:latest

## Continuous integration

GitHub Actions runs the unit, integration, and Selenium tests on pushes and pull requests. Merging a pull request triggers a fresh run on `main`. The badge tracks push runs on `main` and links to the workflow history. Open a run and select **Run pytest suite** to see which tests passed or failed.

To run the same checks locally, use Python 3.11 and Chrome:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -v
```
