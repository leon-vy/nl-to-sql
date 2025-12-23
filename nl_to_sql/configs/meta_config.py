SCHEMA_META = """
Tables disponibles:

- dim_meta_accounts (
    account_id STRING,
    account_name STRING
)

- dim_meta_ads (
    account_id STRING,
    campaign_id STRING,
    adset_id STRING,
    ad_id STRING,
    ad_name STRING,
    media_type_from_ad_name STRING
)

- dim_meta_adsets (
    account_id STRING,
    account_name STRING,
    campaign_id STRING,
    adset_id STRING,
    adset_name STRING
)

- dim_meta_campaigns (
    account_id STRING,
    account_name STRING,
    campaign_id STRING,
    campaign_name STRING
)

- dim_meta_custom_conversions (
    creation_time STRING,
    account_id STRING,
    custom_conv_id STRING,
    custom_conv_name STRING,
    description STRING,
    rule STRING
)

- dim_meta_fb_pixel_custom (
    account_id STRING,
    custom_conv_name STRING
)

- fct_meta_audience_stats (
    date DATE,
    account_id STRING,
    account_name STRING,
    campaign_id STRING,
    campaign_name STRING,
    adset_id STRING,
    adset_name STRING,
    ad_id STRING,
    age STRING,
    gender STRING,
    impressions INTEGER,
    reach INTEGER,
    clicks INTEGER,
    link_clicks INTEGER,
    unique_clicks INTEGER,
    outbound_clicks INTEGER,
    spend FLOAT,
    purchases INTEGER,
    revenue FLOAT,
    add_to_cart INTEGER,
    landing_page_views INTEGER,
    initiate_checkout INTEGER,
    leads INTEGER,
    on_fb_leads INTEGER,
    post_engagement INTEGER,
    page_likes INTEGER,
    post_shares INTEGER,
    post_comments INTEGER,
    post_reactions INTEGER,
    app_installs INTEGER,
    event_responses INTEGER,
    contacts INTEGER,
    results INTEGER,
    video_2s_views INTEGER,
    video_3s_views INTEGER,
    video_30s_views INTEGER,
    video_p25_views INTEGER,
    video_p75_views INTEGER,
    video_p100_views INTEGER,
    thruplays INTEGER
)
- fct_meta_basic_stats (
    date DATE,
    account_id STRING,
    account_name STRING,
    campaign_id STRING,
    campaign_name STRING,
    adset_id STRING,
    adset_name STRING,
    ad_id STRING,
    impressions INTEGER,
    reach INTEGER,
    clicks INTEGER,
    link_clicks INTEGER,
    unique_clicks INTEGER,
    outbound_clicks INTEGER,
    spend FLOAT,
    purchases INTEGER,
    revenue FLOAT,
    add_to_cart INTEGER,
    landing_page_views INTEGER,
    initiate_checkout INTEGER,
    leads INTEGER,
    on_fb_leads INTEGER,
    post_engagement INTEGER,
    page_likes INTEGER,
    post_shares INTEGER,
    post_comments INTEGER,
    post_reactions INTEGER,
    app_installs INTEGER,
    event_responses INTEGER,
    contacts INTEGER,
    results INTEGER,
    video_2s_views INTEGER,
    video_3s_views INTEGER,
    video_30s_views INTEGER,
    video_p25_views INTEGER,
    video_p75_views INTEGER,
    video_p100_views INTEGER,
    thruplays INTEGER
)

- fct_meta_custom_conversion_stats (
    date DATE,
    account_id STRING,
    campaign_id STRING,
    adset_id STRING,
    ad_id STRING,
    custom_conv_id STRING,
    conversions INTEGER
)

- fct_meta_device_stats (
    date DATE,
    account_id STRING,
    account_name STRING,
    campaign_id STRING,
    campaign_name STRING,
    adset_id STRING,
    adset_name STRING,
    ad_id STRING,
    device STRING,
    platform STRING,
    placement STRING,
    impressions INTEGER,
    reach INTEGER,
    clicks INTEGER,
    link_clicks INTEGER,
    unique_clicks INTEGER,
    outbound_clicks INTEGER,
    spend FLOAT,
    purchases INTEGER,
    revenue FLOAT,
    add_to_cart INTEGER,
    landing_page_views INTEGER,
    initiate_checkout INTEGER,
    leads INTEGER,
    on_fb_leads INTEGER,
    post_engagement INTEGER,
    page_likes INTEGER,
    post_shares INTEGER,
    post_comments INTEGER,
    post_reactions INTEGER,
    app_instills INTEGER,
    event_responses INTEGER,
    contacts INTEGER,
    results INTEGER,
    video_2s_views INTEGER,
    video_3s_views INTEGER,
    video_30s_views INTEGER,
    video_p25_views INTEGER,
    video_p75_views INTEGER,
    video_p100_views INTEGER,
    thruplays INTEGER
)

- fct_meta_fb_pixel_custom_stats (
    date DATE,
    account_id STRING,
    campaign_id STRING,
    adset_id STRING,
    ad_id STRING,
    custom_conv_name STRING,
    conversions INTEGER
)
"""

META_COLUMNS_DESCRIPTION = {
    "campaign_name": {
        "name": "Campaign Name",
        "description": "The name of the campaign"
    },
    "campaign_id": {
        "name": "Campaign ID",
        "description": "Unique identifier for the campaign"
    },
    "adset_name": {
        "name": "Ad Set Name",
        "description": "The name of the ad set"
    },
    "adset_id": {
        "name": "Ad Set ID",
        "description": "Unique identifier for the ad set"
    },
    "ad_name": {
        "name": "Ad Name",
        "description": "The name of the ad"
    },
    "ad_id": {
        "name": "Ad ID",
        "description": "Unique identifier for the ad"
    },
    "date": {
        "name": "Time (Day, Week, Month)",
        "description": "Time breakdown for performance analysis"
    },
    "age": {
        "name": "Age",
        "description": "Age group of the audience"
    },
    "gender": {
        "name": "Gender",
        "description": "Gender of the audience"
    },
    "platform": {
        "name": "Platform",
        "description": "Platform where the ad was displayed (Facebook, Instagram, Messenger)"
    },
    "placement": {
        "name": "Placement",
        "description": "Placement type (Feed, Stories, Right Column, etc.)"
    },
    "device": {
        "name": "Device",
        "description": "Device type (iPhone, Android, Desktop, etc.)"
    },
    "impressions": {
        "name": "Impressions",
        "description": "Number of times your ad was shown"
    },
    "reach": {
        "name": "Reach",
        "description": "Unique users who saw your ad"
    },
    "frequency": {
        "name": "Frequency",
        "description": "Average number of times each person saw your ad"
    },
    "clicks": {
        "name": "Clicks (All)",
        "description": "Total clicks on your ad"
    },
    "link_clicks": {
        "name": "Link Clicks",
        "description": "Clicks on links to select destinations"
    },
    "unique_clicks": {
        "name": "Unique Link Clicks",
        "description": "Unique users who clicked on links"
    },
    "outbound_clicks": {
        "name": "Outbound Clicks",
        "description": "Clicks that take users off Facebook-owned properties"
    },
    "landing_page_views": {
        "name": "Landing Page Views",
        "description": "Views of your ad's destination page after clicking"
    },
    "cpc": {
        "name": "Cost Per Click (CPC)",
        "description": "Average cost for each click"
    },
    "cpm": {
        "name": "Cost Per 1,000 Impressions (CPM)",
        "description": "Cost to reach 1,000 impressions"
    },
    "ctr": {
        "name": "Click-Through Rate (CTR)",
        "description": "Percentage of impressions that resulted in a click"
    },
    "outbound_clicks_ctr": {
        "name": "Outbound CTR",
        "description": "Percentage of impressions that resulted in outbound clicks"
    },
    "cpr": {
        "name": "Cost Per Result",
        "description": "Average cost per defined result (conversion, lead, etc.)"
    },
    "results": {
        "name": "Results",
        "description": "Number of desired outcomes achieved"
    },
    "results_rate": {
        "name": "Result Rate",
        "description": "Percentage of results out of total impressions"
    },
    "spend": {
        "name": "Amount Spent",
        "description": "Total ad spend"
    },
    "roas": {
        "name": "ROAS (Return on Ad Spend)",
        "description": "Revenue generated per dollar spent"
    },
    "cvr": {
        "name": "Conversion Rate (CVR)",
        "description": "Percentage of clicks that resulted in conversions"
    },
    "cpa": {
        "name": "Cost per Conversion/Acquisition (CPA)",
        "description": "Average cost for each conversion"
    },
    "purchases": {
        "name": "Website Purchases",
        "description": "Number of purchases attributed to the ad"
    },
    "revenue": {
        "name": "Website Purchase Conversion Value",
        "description": "Total value of purchases attributed to the ad"
    },
    "avg_revenue": {
        "name": "Average Purchase Value",
        "description": "Average value per purchase"
    },
    "add_to_cart": {
        "name": "Add to Cart",
        "description": "Number of add-to-cart events"
    },
    "cost_per_add_to_cart": {
        "name": "Cost per Add to Cart",
        "description": "Average cost per add-to-cart event"
    },
    "initiate_checkout": {
        "name": "Initiate Checkout",
        "description": "Number of checkout initiations"
    },
    "cost_per_initiate_checkout": {
        "name": "Cost per Checkout Initiated",
        "description": "Average cost per initiated checkout"
    },
    "leads": {
        "name": "Leads",
        "description": "Number of leads generated"
    },
    "cpl": {
        "name": "Cost per Lead (CPL)",
        "description": "Average cost per lead"
    },
    "on_fb_leads": {
        "name": "On-Facebook Leads",
        "description": "Leads generated directly on Facebook"
    },
    "post_engagement": {
        "name": "Post Engagement",
        "description": "Total actions on your ad (likes, comments, shares, etc.)"
    },
    "page_likes": {
        "name": "Page Likes",
        "description": "Number of page likes attributed to your ad"
    },
    "post_shares": {
        "name": "Post Shares",
        "description": "Number of shares of your ad"
    },
    "post_comments": {
        "name": "Post Comments",
        "description": "Number of comments on your ad"
    },
    "post_reactions": {
        "name": "Post Reactions",
        "description": "Number of reactions (like, love, haha, etc.)"
    },
    "video_2s_views": {
        "name": "Video Views (2s)",
        "description": "Number of times your video was viewed for at least 2 seconds"
    },
    "video_3s_views": {
        "name": "Video Views (3s)",
        "description": "Number of times your video was viewed for at least 3 seconds"
    },
    "video_30s_views": {
        "name": "Video Views (30s)",
        "description": "Number of times your video was viewed for at least 30 seconds"
    },
    "video_p25_views": {
        "name": "Video Views at 25%",
        "description": "Views where at least 25% of the video was watched"
    },
    "video_p75_views": {
        "name": "Video Views at 75%",
        "description": "Views where at least 75% of the video was watched"
    },
    "video_p100_views": {
        "name": "Video Views at 100%",
        "description": "Views where 100% of the video was watched"
    },
    "cpv": {
        "name": "Cost per Video View",
        "description": "Average cost per video view"
    },
    "thruplays": {
        "name": "ThruPlays",
        "description": "Number of times ThruPlays was viewed"
    },
    "thruplays_rate": {
        "name": "ThruPlays Rate",
        "description": "Percentage of impressions that resulted in a ThruPlay"
    },
    "instant_experience_view_time": {
        "name": "Instant Experience View Time",
        "description": "Average time spent viewing your Instant Experience ad"
    },
    "app_install": {
        "name": "App Installs",
        "description": "Number of app installs attributed to your ad"
    },
    "cost_per_app_install": {
        "name": "Cost per App Install",
        "description": "Average cost per app install"
    },
    "event_responses": {
        "name": "Event Responses",
        "description": "Number of users who responded to an event ad"
    },
    "contacts": {
        "name": "Contacts",
        "description": "Number of contact events (e.g., form submissions)"
    },
    "cost_per_contact": {
        "name": "Cost per Contact",
        "description": "Average cost per contact event"
    }
}

