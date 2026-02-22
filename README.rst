Faker Module - Python Extra Credit
===================================

A simple demonstration of the ``faker`` Python module, which generates
realistic fake data for testing and development purposes.

Why Faker?
----------

When building applications, you often need sample data to test with —
but making it up by hand is tedious. The ``faker`` module solves this
by generating realistic names, emails, addresses, and much more with
a single line of code. It's widely used in professional software development
for populating test databases and prototyping applications.

Installation
------------

``faker`` is not part of the Python standard library, so you need to install it first.
Run the following command in your terminal::

    pip install faker

Requirements
------------

- Python 3.6 or higher
- pip

How to Run
----------

1. Clone this repository::

    git clone https://github.com/YOUR_USERNAME/faker-demo.git

2. Navigate into the project folder::

    cd faker-demo

3. Install the faker module::

    pip install faker

4. Run the example script::

    python faker_examples.py

Expected Output
---------------

::

    === Fake Person ===
    Name:     John Martinez
    Email:    john.martinez@example.com
    Phone:    (555) 123-4567
    Address:  123 Main St, New York, NY 10001

    === Fake Company ===
    Company:  Smith and Associates
    Job:      Software Engineer
    Website:  https://example.com

    === Fake Internet Data ===
    Username: cool_user42
    Password: xK9#mP2$qL
    IPv4:     192.168.1.1

    === 5 Fake Users ===
    1. Jane Doe | jane@example.com | Chicago
    2. Bob Smith | bob@example.com | Houston
    ...

Note: Output will be different every time you run it — that's the point!

What the Code Demonstrates
---------------------------

- Generating fake personal info (name, email, phone, address)
- Generating fake company data (company name, job title, website)
- Generating fake internet data (username, password, IP address)
- Looping to generate multiple fake records at once

Official Documentation
-----------------------

https://faker.readthedocs.io/en/master/
