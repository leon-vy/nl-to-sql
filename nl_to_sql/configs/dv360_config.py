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

