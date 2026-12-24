--
-- PostgreSQL database dump
--

\restrict Ggme27Z4tBQSaZ2g5K7eO7viQSymvYC8p953LfqSAFcahQ4lVPuuMFObtQ0iHm4

-- Dumped from database version 17.12 (Homebrew)
-- Dumped by pg_dump version 17.12 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: food_order; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA food_order;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: menu_items; Type: TABLE; Schema: food_order; Owner: -
--

CREATE TABLE food_order.menu_items (
    item_id integer NOT NULL,
    item_name character varying(100) NOT NULL,
    unit_price numeric(10,2) NOT NULL,
    is_available boolean DEFAULT true NOT NULL,
    stock integer DEFAULT 10 NOT NULL,
    CONSTRAINT menu_items_stock_check CHECK ((stock >= 0)),
    CONSTRAINT menu_items_unit_price_check CHECK ((unit_price >= (0)::numeric))
);


--
-- Name: menu_items_item_id_seq; Type: SEQUENCE; Schema: food_order; Owner: -
--

CREATE SEQUENCE food_order.menu_items_item_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: menu_items_item_id_seq; Type: SEQUENCE OWNED BY; Schema: food_order; Owner: -
--

ALTER SEQUENCE food_order.menu_items_item_id_seq OWNED BY food_order.menu_items.item_id;


--
-- Name: order_items; Type: TABLE; Schema: food_order; Owner: -
--

CREATE TABLE food_order.order_items (
    order_id integer NOT NULL,
    item_id integer NOT NULL,
    qty integer NOT NULL,
    unit_price numeric(10,2) NOT NULL,
    CONSTRAINT order_items_qty_check CHECK ((qty > 0)),
    CONSTRAINT order_items_unit_price_check CHECK ((unit_price >= (0)::numeric))
);


--
-- Name: orders; Type: TABLE; Schema: food_order; Owner: -
--

CREATE TABLE food_order.orders (
    order_id integer NOT NULL,
    user_id integer NOT NULL,
    status character varying(30) DEFAULT 'Pending'::character varying NOT NULL,
    total_amount numeric(10,2) NOT NULL,
    delivery_address text NOT NULL,
    order_date timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL,
    CONSTRAINT orders_total_amount_check CHECK ((total_amount >= (0)::numeric))
);


--
-- Name: orders_order_id_seq; Type: SEQUENCE; Schema: food_order; Owner: -
--

CREATE SEQUENCE food_order.orders_order_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: orders_order_id_seq; Type: SEQUENCE OWNED BY; Schema: food_order; Owner: -
--

ALTER SEQUENCE food_order.orders_order_id_seq OWNED BY food_order.orders.order_id;


--
-- Name: users; Type: TABLE; Schema: food_order; Owner: -
--

CREATE TABLE food_order.users (
    user_id integer NOT NULL,
    user_name character varying(100) NOT NULL,
    email character varying(150) NOT NULL,
    address text NOT NULL,
    phone_no character varying(20)
);


--
-- Name: users_user_id_seq; Type: SEQUENCE; Schema: food_order; Owner: -
--

CREATE SEQUENCE food_order.users_user_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: users_user_id_seq; Type: SEQUENCE OWNED BY; Schema: food_order; Owner: -
--

ALTER SEQUENCE food_order.users_user_id_seq OWNED BY food_order.users.user_id;


--
-- Name: menu_items item_id; Type: DEFAULT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.menu_items ALTER COLUMN item_id SET DEFAULT nextval('food_order.menu_items_item_id_seq'::regclass);


--
-- Name: orders order_id; Type: DEFAULT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.orders ALTER COLUMN order_id SET DEFAULT nextval('food_order.orders_order_id_seq'::regclass);


--
-- Name: users user_id; Type: DEFAULT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.users ALTER COLUMN user_id SET DEFAULT nextval('food_order.users_user_id_seq'::regclass);


--
-- Data for Name: menu_items; Type: TABLE DATA; Schema: food_order; Owner: -
--

COPY food_order.menu_items (item_id, item_name, unit_price, is_available, stock) FROM stdin;
2	Rajma Rice	150.00	t	10
3	Chole Bhature	180.00	t	10
4	Masala Dosa	140.00	t	10
5	Paneer Butter Masala	240.00	t	10
6	Dal Makhani	210.00	t	10
7	Butter Naan	50.00	t	10
8	Garlic Naan	65.00	t	10
9	Jeera Rice	130.00	t	10
10	Veg Biryani	220.00	t	10
11	Chicken Biryani	280.00	t	10
12	Kadai Paneer	250.00	t	10
13	Shahi Paneer	240.00	t	10
14	Pav Bhaji	130.00	t	10
15	Aloo Paratha	90.00	t	10
16	Paneer Paratha	120.00	t	10
17	Idli Sambar	90.00	t	10
18	Vada Sambar	100.00	t	10
19	Veg Momos	110.00	t	10
20	Paneer Tikka	260.00	t	10
21	Veg Chowmein	140.00	t	10
22	Hakka Noodles	160.00	t	10
23	Veg Manchurian	170.00	t	10
24	Margherita Pizza	250.00	t	10
25	Veg Burger	95.00	t	10
26	French Fries	100.00	t	10
27	Cold Coffee	120.00	t	10
28	Mango Lassi	110.00	t	10
29	Gulab Jamun	80.00	t	10
30	Chocolate Milkshake	150.00	t	10
1	Dosa	120.00	t	8
\.


--
-- Data for Name: order_items; Type: TABLE DATA; Schema: food_order; Owner: -
--

COPY food_order.order_items (order_id, item_id, qty, unit_price) FROM stdin;
4	1	2	120.00
4	2	1	150.00
5	1	2	120.00
5	2	1	150.00
6	1	2	120.00
\.


--
-- Data for Name: orders; Type: TABLE DATA; Schema: food_order; Owner: -
--

COPY food_order.orders (order_id, user_id, status, total_amount, delivery_address, order_date) FROM stdin;
2	1	pending	390.00		2026-12-21 04:36:17.29362
3	1	pending	390.00		2026-12-21 04:38:02.457363
4	1	pending	390.00		2026-12-21 04:42:33.389826
5	1	pending	390.00		2026-12-21 04:44:55.50598
6	1	pending	240.00		2026-12-22 08:37:02.571575
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: food_order; Owner: -
--

COPY food_order.users (user_id, user_name, email, address, phone_no) FROM stdin;
1	Aman	aman@example.com	Rohini, Delhi	9876543210
4	Test User	test2@example.com	Delhi	\N
\.


--
-- Name: menu_items_item_id_seq; Type: SEQUENCE SET; Schema: food_order; Owner: -
--

SELECT pg_catalog.setval('food_order.menu_items_item_id_seq', 30, true);


--
-- Name: orders_order_id_seq; Type: SEQUENCE SET; Schema: food_order; Owner: -
--

SELECT pg_catalog.setval('food_order.orders_order_id_seq', 7, true);


--
-- Name: users_user_id_seq; Type: SEQUENCE SET; Schema: food_order; Owner: -
--

SELECT pg_catalog.setval('food_order.users_user_id_seq', 4, true);


--
-- Name: menu_items menu_items_pkey; Type: CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.menu_items
    ADD CONSTRAINT menu_items_pkey PRIMARY KEY (item_id);


--
-- Name: order_items order_items_pkey; Type: CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.order_items
    ADD CONSTRAINT order_items_pkey PRIMARY KEY (order_id, item_id);


--
-- Name: orders orders_pkey; Type: CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.orders
    ADD CONSTRAINT orders_pkey PRIMARY KEY (order_id);


--
-- Name: users users_email_key; Type: CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (user_id);


--
-- Name: order_items order_items_item_id_fkey; Type: FK CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.order_items
    ADD CONSTRAINT order_items_item_id_fkey FOREIGN KEY (item_id) REFERENCES food_order.menu_items(item_id);


--
-- Name: order_items order_items_order_id_fkey; Type: FK CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.order_items
    ADD CONSTRAINT order_items_order_id_fkey FOREIGN KEY (order_id) REFERENCES food_order.orders(order_id) ON DELETE CASCADE;


--
-- Name: orders orders_user_id_fkey; Type: FK CONSTRAINT; Schema: food_order; Owner: -
--

ALTER TABLE ONLY food_order.orders
    ADD CONSTRAINT orders_user_id_fkey FOREIGN KEY (user_id) REFERENCES food_order.users(user_id);


--
-- PostgreSQL database dump complete
--

\unrestrict Ggme27Z4tBQSaZ2g5K7eO7viQSymvYC8p953LfqSAFcahQ4lVPuuMFObtQ0iHm4

