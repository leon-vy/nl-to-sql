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
        "description": "Views of your ad’s destination page after clicking"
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

SCHEMA_DV360 = """
Tables disponibles:

- dim_dv360_advertisers (
    advertiser_id STRING,
    advertiser STRING,
    currency STRING
)

- dim_dv360_campaigns (
    advertiser_id STRING,
    campaign_id STRING,
    campaign STRING,
    rn INTEGER
)

- dim_dv360_creatives (
    creative_id STRING,
    creative STRING,
    creative_type STRING,
    rn INTEGER
)

- dim_dv360_insertion_orders (
    advertiser_id STRING,
    campaign_id STRING,
    insertion_order_id STRING,
    insertion_order STRING,
    rn INTEGER
)

- dim_dv360_line_items (
    advertiser_id STRING,
    campaign_id STRING,
    insertion_order_id STRING,
    line_item_id STRING,
    line_item STRING
)

- dim_dv360_regions (
    country STRING,
    country_name STRING,
    region_id STRING,
    region STRING
)

- dim_dv360_youtube_ads (
    advertiser_id STRING,
    insertion_order_id STRING,
    line_item_id STRING,
    line_item STRING,
    youtube_ad_group_id STRING,
    youtube_ad_group STRING,
    youtube_ad_id STRING,
    youtube_ad STRING
)

- fct_dv360_reach_stats (
    date DATE,
    advertiser_id STRING,
    campaign_id STRING,
    insertion_order_id STRING,
    line_item_id STRING,
    line_item STRING,
    creative_id STRING,
    country STRING,
    device_type STRING,
    impressions INTEGER,
    billable_impressions INTEGER,
    interactive_impressions INTEGER,
    active_view_viewable_impressions INTEGER,
    active_view_eligible_impressions INTEGER,
    active_view_measurable_impressions INTEGER,
    active_view_not_measurable_impressions INTEGER,
    clicks INTEGER,
    total_conversions INTEGER,
    post_click_conversions INTEGER,
    post_view_conversions INTEGER,
    reach INTEGER
)

- fct_dv360_standard_stats (
    date DATE,
    advertiser_id STRING,
    campaign_id STRING,
    insertion_order_id STRING,
    line_item_id STRING,
    line_item STRING,
    creative_id STRING,
    media_type STRING,
    ad_type STRING,
    ad_position STRING,
    country STRING,
    region_id STRING,
    device_type STRING,
    impressions INTEGER,
    billable_impressions INTEGER,
    provisional_impressions INTEGER,
    interactive_impressions INTEGER,
    active_view_viewable_impressions INTEGER,
    active_view_eligible_impressions INTEGER,
    active_view_measurable_impressions INTEGER,
    active_view_not_measurable_impressions INTEGER,
    clicks INTEGER,
    total_conversions INTEGER,
    post_click_conversions INTEGER,
    post_view_conversions INTEGER,
    engagements INTEGER,
    spend FLOAT,
    media_cost FLOAT,
    trueview_views INTEGER,
    starts_video INTEGER,
    pauses_video INTEGER,
    skips_video INTEGER,
    video_p25_views INTEGER,
    video_p50_views INTEGER,
    video_p75_views INTEGER,
    video_p100_views INTEGER
)

- fct_dv360_youtube_conv_stats (
    date DATE,
    advertiser_id STRING,
    insertion_order_id STRING,
    line_item_id STRING,
    line_item STRING,
    youtube_ad_group_id STRING,
    youtube_ad_id STRING,
    conversions INTEGER,
    conversions_google_paid_channels INTEGER,
    view_through_conversion INTEGER,
    store_visit_conversions INTEGER,
    view_through_store_visits INTEGER,
    conversion_value FLOAT
)

- fct_dv360_youtube_stats (
    date DATE,
    advertiser_id STRING,
    insertion_order_id STRING,
    line_item_id STRING,
    line_item STRING,
    youtube_ad_group_id STRING,
    youtube_ad_id STRING,
    impressions INTEGER,
    impressions_co_viewed INTEGER,
    active_view_viewable_impressions INTEGER,
    active_view_eligible_impressions INTEGER,
    active_view_measurable_impressions INTEGER,
    active_view_not_measurable_impressions INTEGER,
    clicks INTEGER,
    card_clicks INTEGER,
    spend FLOAT,
    media_cost FLOAT,
    trueview_views INTEGER,
    engagements_youtube INTEGER,
    earned_likes INTEGER,
    earned_playlist_additions INTEGER,
    earned_shares INTEGER,
    earned_subscribers INTEGER,
    earned_views INTEGER
)
"""


DV360_COLUMNS_DESCRIPTION = {
    "advertiser_id": {
        "name": "Advertiser ID",
        "description": "Unique identifier for the advertiser"
    },
    "advertiser": {
        "name": "Advertiser",
        "description": "Name of the advertiser"
    },
}