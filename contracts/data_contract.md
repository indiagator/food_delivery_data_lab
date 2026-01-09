# Data Contract

The AI reasoning layer is permitted to consume ONLY the following datasets:

- v_city_delivery_health
- v_partner_fairness
- v_kitchen_stress
- v_exec_summary

Raw event data and intermediate derived tables are explicitly excluded.

All AI reasoning must be grounded in the fields exposed by these views.
