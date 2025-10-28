import pandas as pd
import plotly.express as px
import plotly.io as pio

# Load CSV
df = pd.read_csv('USvideos.csv')

# Convert publish_time to datetime (if the column exists)
if 'publish_time' in df.columns:
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['publish_hour'] = df['publish_time'].dt.hour

# Group by unique video_id and get the max views, likes, etc.
video_stats = df.groupby(['video_id', 'title', 'channel_title'], as_index=False)[['views', 'likes', 'dislikes', 'comment_count']].max()

# Calculate engagement rate
video_stats['engagement_rate'] = (video_stats['likes'] + video_stats['dislikes'] + video_stats['comment_count']) / video_stats['views'] * 100

# Define top_videos
top_videos = video_stats.sort_values('views', ascending=False).head(10)

# Create figures
fig1 = px.bar(
    top_videos, 
    x='title', 
    y='views', 
    hover_data=['channel_title', 'likes', 'dislikes', 'comment_count'],
    title="Top 10 Trending YouTube Videos by Views (US)"
)

fig2 = px.scatter(
    video_stats,
    x='views',
    y='likes',
    hover_data=['title', 'channel_title'],
    title='Correlation Between Views and Likes on YouTube Trending Videos',
)

top_engagement = video_stats.nlargest(10, 'engagement_rate')
fig3 = px.bar(
    top_engagement,
    x='title',
    y='engagement_rate',
    title='Top 10 Videos by Engagement Rate (%)',
    hover_data=['channel_title', 'views']
)

# Create a single HTML file with all charts
with open('youtube_dashboard.html', 'w') as f:
    f.write('''
    <html>
        <head>
            <title>YouTube Trending Videos Analysis</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                .chart { margin: 40px 0; }
                h1 { color: #333; text-align: center; }
                .description { text-align: center; color: #666; }
            </style>
        </head>
        <body>
            <h1>YouTube Trending Videos Analysis Dashboard</h1>
            <p class="description">Interactive analysis of YouTube trending video metrics</p>
    ''')
    
    # Add each chart to the HTML
    f.write('<div class="chart">')
    f.write(pio.to_html(fig1, include_plotlyjs='cdn'))
    f.write('</div>')
    
    f.write('<div class="chart">')
    f.write(pio.to_html(fig2, include_plotlyjs='cdn'))
    f.write('</div>')
    
    f.write('<div class="chart">')
    f.write(pio.to_html(fig3, include_plotlyjs='cdn'))
    f.write('</div>')
    
    # Add publish hour chart if available
    if 'publish_hour' in df.columns:
        avg_views_by_hour = df.groupby('publish_hour')['views'].mean().reset_index()
        fig4 = px.line(
            avg_views_by_hour,
            x='publish_hour',
            y='views',
            markers=True,
            title='Average Views by Publish Hour (Best Time to Upload)',
        )
        f.write('<div class="chart">')
        f.write(pio.to_html(fig4, include_plotlyjs='cdn'))
        f.write('</div>')
    
    f.write('</body></html>')

print("Dashboard created: youtube_dashboard.html")
print("Open this file in your web browser to see the interactive dashboard!")