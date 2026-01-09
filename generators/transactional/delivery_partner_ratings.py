from v1.bias_config_v1 import EXPERIENCE_RATING_BIAS

import random

# THIS FILE IS NOT IS USE AND WILL BE MODIFIED LATER

raw_rating = random.uniform(3.0, 5.0)
# partner data is picked up from delivery_partners.parquet
biased_rating = raw_rating + EXPERIENCE_RATING_BIAS[partner.experience_level]

final_rating = max(1.0, min(5.0, round(biased_rating, 1)))
