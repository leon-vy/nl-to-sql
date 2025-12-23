SCHEMA_GADS = """
Tables disponibles:

- dim_gads_ad_group_audience_segments (
    customer_id STRING,
    criterion_id STRING,
    ad_group_id STRING,
    ad_group_name STRING,
    category_id STRING,
    display_name STRING,
    criterion_type STRING,
    segment STRING
)

- dim_gads_ad_groups (
    ad_group_id STRING,
    campaign_id STRING,
    customer_id STRING,
    ad_group_name STRING,
    ad_group_type STRING,
    ad_group_status STRING
)

- dim_gads_age_range (
    customer_id STRING,
    criterion_id STRING,
    ad_group_id STRING,
    campaign_id STRING,
    age_range STRING
)

- dim_gads_audience_segments (
    customer_id STRING,
    criterion_id STRING,
    campaign_id STRING,
    campaign_name STRING,
    category_id STRING,
    display_name STRING,
    criterion_type STRING,
    segment STRING
)

- dim_gads_campaigns (
    customer_id STRING,
    campaign_id STRING,
    campaign_name STRING,
    campaign_type STRING,
    campaign_status STRING,
    campaign_labels STRING
)

- dim_gads_customers (
    customer_id STRING,
    customer_name STRING,
    currency STRING,
    time_zone STRING
)

- dim_gads_gender (
    customer_id STRING,
    criterion_id STRING,
    ad_group_id STRING,
    campaign_id STRING,
    gender STRING
)

- dim_gads_keywords (
    criterion_id STRING,
    ad_group_id STRING,
    campaign_id STRING,
    customer_id STRING,
    keyword STRING,
    match_type STRING
)

- fct_gads_ad_group_audience_stats (
    date DATE,
    criterion_id STRING,
    customer_id STRING,
    ad_group_id STRING,
    campaign_id STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT,
    engagements INTEGER,
    video_views INTEGER
)

- fct_gads_age_range_stats (
    date DATE,
    customer_id STRING,
    campaign_id STRING,
    criterion_id STRING,
    ad_group_id STRING,
    device STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT
)

- fct_gads_audience_stats (
    date DATE,
    criterion_id STRING,
    customer_id STRING,
    campaign_id STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT
)

- fct_gads_campaign_stats (
    date DATE,
    customer_id STRING,
    campaign_id STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT,
    search_impression_share FLOAT,
    search_top_impression_share FLOAT,
    search_absolute_top_impression_share FLOAT,
    search_budget_lost_impression_share FLOAT,
    search_budget_lost_top_impression_share FLOAT,
    search_budget_lost_absolute_top_impression_share FLOAT,
    eligible_search_impressions FLOAT,
    search_top_impressions FLOAT,
    search_absolute_top_impressions FLOAT,
    search_budget_lost_impressions FLOAT,
    search_budget_lost_top_impressions FLOAT,
    search_budget_lost_absolute_top_impressions FLOAT,
    engagements INTEGER,
    video_views INTEGER,
    video_p25_rate FLOAT,
    video_p25_views FLOAT,
    video_p50_rate FLOAT,
    video_p50_views FLOAT,
    video_p75_rate FLOAT,
    video_p75_views FLOAT,
    video_p100_rate FLOAT,
    video_p100_views FLOAT
)

- fct_gads_device_stats (
    date DATE,
    customer_id STRING,
    campaign_id STRING,
    device STRING,
    placement STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT
)

- fct_gads_gender_stats (
    date DATE,
    customer_id STRING,
    campaign_id STRING,
    criterion_id STRING,
    ad_group_id STRING,
    device STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT
)

- fct_gads_keyword_stats (
    date DATE,
    customer_id STRING,
    campaign_id STRING,
    criterion_id STRING,
    ad_group_id STRING,
    ad_network STRING,
    spend FLOAT,
    clicks INTEGER,
    interactions INTEGER,
    impressions INTEGER,
    conversions FLOAT,
    conversion_value FLOAT,
    search_impression_share FLOAT,
    search_top_impression_share FLOAT,
    search_absolute_top_impression_share FLOAT,
    search_budget_lost_top_impression_share FLOAT,
    search_budget_lost_absolute_top_impression_share FLOAT,
    eligible_search_impressions FLOAT,
    search_top_impressions FLOAT,
    search_absolute_top_impressions FLOAT,
    search_budget_lost_top_impressions FLOAT,
    search_budget_lost_absolute_top_impressions FLOAT
)
"""

GADS_COLUMNS_DESCRIPTION = {
    "customer_name": {
        "name": "Customer Name",
        "description": "Name of the advertiser account"
    },
    "customer_id": {
        "name": "Customer Id",
        "description": "Unique numeric ID of the advertiser account"
    },
    "campaign_name": {
        "name": "Campaign Name",
        "description": "Name of the campaign within the account"
    },
    "campaign_id": {
        "name": "Campaign Id",
        "description": "Unique numeric ID of the campaign"
    },
    "campaign_status": {
        "name": "Campaign Status",
        "description": "Status of the campaign (active, paused, removed)"
    },
    "campaign_type": {
        "name": "Campaign Advertising Channel Type",
        "description": "Main network type (Search, PMax, etc.)"
    },
    "campaign_label": {
        "name": "Label",
        "description": "Custom tags for organization and reporting"
    },
    "ad_group_name": {
        "name": "Ad Group Name",
        "description": "Name of the ad group within the campaign"
    },
    "ad_group_id": {
        "name": "Ad Group Id",
        "description": "Unique numeric ID of the ad group"
    },
    "ad_group_status": {
        "name": "Ad Group Status",
        "description": "Status of the ad group (active, paused, removed)"
    },
    "ad_network": {
        "name": "Ad Network",
        "description": "Where the ad was shown (Google Search, Search partners, Display, YouTube, etc.)"
    },
    "keyword": {
        "name": "Keyword",
        "description": "Text of the keyword"
    },
    "date": {
        "name": "Time (Day, Week, Month)",
        "description": "Reporting period granularity"
    },
    "age": {
        "name": "Age",
        "description": "Age range of the audience segment"
    },
    "gender": {
        "name": "Gender",
        "description": "Gender category of the audience segment"
    },
    "device": {
        "name": "Device",
        "description": "Device type where the ad appeared (computer, mobile, tablet)"
    },
    "placement": {
        "name": "Placement",
        "description": "Position of the ad"
    },
    "clicks": {
        "name": "Clicks",
        "description": "Number of clicks on the ad"
    },
    "spend": {
        "name": "Amount Spent",
        "description": "Total spend for the selected period"
    },
    "conversions": {
        "name": "Conversions",
        "description": "Number of completed conversion actions"
    },
    "conversion_name": {
        "name": "Conversion Name",
        "description": "Name of the specific conversion action"
    },
    "conversion_category": {
        "name": "Conversion Action Category",
        "description": "Type of conversion (purchase, lead, signup, etc.)"
    },
    "conversion_value": {
        "name": "Conversion Value",
        "description": "Total value of conversions"
    },
    "impressions": {
        "name": "Impressions",
        "description": "Number of times the ad was shown"
    },
    "search_impression_share": {
        "name": "Search Impression Share",
        "description": "Impressions received on Search divided by eligible impressions"
    },
    "search_budget_lost_impression_share": {
        "name": "Search Lost Impression Share (budget)",
        "description": "Percent of missed Search impressions due to low budget"
    },
    "search_abs_top_impression_share": {
        "name": "Search Absolute Top Impression Share",
        "description": "Percent of impressions served in the most prominent Search position"
    },
    "search_budget_lost_abs_top_impression_share": {
        "name": "Search Lost Absolute Top Impression Share (budget)",
        "description": "How often the ad didn't appear as the first ad due to low budget"
    },
    "search_top_impression_share": {
        "name": "Search Top Impression Share",
        "description": "Share of impressions above organic search results compared to eligible impressions"
    },
    "search_budget_lost_top_impression_share": {
        "name": "Search Lost Top Impression Share (budget)",
        "description": "Percent of missed top-of-page impressions due to low budget"
    },
    "engagements": {
        "name": "Engagements",
        "description": "Number of measurable user engagements (clicks, views, etc.)"
    },
    "interactions": {
        "name": "Interactions",
        "description": "Any measurable action taken on the ad"
    },
    "video_views": {
        "name": "Video Views",
        "description": "Number of times a video ad was viewed"
    },
    "video_p25_rate": {
        "name": "Video Views at 25%",
        "description": "Percentage of impressions where viewers watched ≥ 25% of the video"
    },
    "video_p50_rate": {
        "name": "Video Views at 50%",
        "description": "Percentage of impressions where viewers watched ≥ 50% of the video"
    },
    "video_p75_rate": {
        "name": "Video Views at 75%",
        "description": "Percentage of impressions where viewers watched ≥ 75% of the video"
    },
    "video_p100_rate": {
        "name": "Video Views at 100%",
        "description": "Percentage of impressions where viewers watched the full video"
    },
    "cpc": {
        "name": "Cost Per Click (CPC)",
        "description": "Average cost paid per click"
    },
    "cpm": {
        "name": "Cost Per 1,000 Impressions (CPM)",
        "description": "Average cost per thousand impressions"
    },
    "ctr": {
        "name": "Click-Through Rate (CTR)",
        "description": "Percentage of impressions that resulted in a click"
    },
    "cvr": {
        "name": "Conversion Rate (CVR)",
        "description": "Percentage of clicks that resulted in a conversion"
    },
    "cpa": {
        "name": "Cost per Conversion/Acquisition (CPA)",
        "description": "Average cost per conversion"
    },
    "cpv": {
        "name": "Cost per Video View",
        "description": "Average cost paid per video view"
    }
}

