import praw
import datetime
from config import (
    CLIENT_ID,
    CLIENT_SECRET,
    USER_AGENT,
    REDDIT_USERNAME,
    REDDIT_PASSWORD,
    KEYWORDS,
    SUBREDDITS,
    TARGET_SUBREDDIT,
)

def search_posts(reddit, subreddit):
    matchingPosts = []

    #searches subreddit for accurate submissions
    for submission in reddit.subreddit(subreddit).top("week", limit=10):
        #checking for keywords in the submission title
        if(KEYWORDS in submission.title):

            #adds posts to 
            matchingPosts.append((submission.title, submission.url, submission.author.name))

    return matchingPosts


def compile_list(reddit, subreddits):
    compiled_content = ""

    for subreddit in subreddits:
        matching_posts = search_posts(reddit, subreddit)
        subreddit_url = f"https://www.reddit.com/r/{subreddit}"
        compiled_content += f"**[{subreddit}](https://www.reddit.com/r/{subreddit}) Top Posts - {datetime.date.today()}**\n\n"

        for i, (title, url, author) in enumerate(matching_posts, start=1):
            compiled_content += f"{i}. [{title}]({url}) by u/{author}\n\n"
    return compiled_content

#Connecting to API
reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT,
    username=REDDIT_USERNAME,
    password=REDDIT_PASSWORD,
)

search_results = compile_list(reddit, SUBREDDITS)

target_subreddit = TARGET_SUBREDDIT
subreddit = reddit.subreddit(target_subreddit)

if not compile_list:
    #if the list turned up empty, meaning no matching posts were found
    results = subreddit.submit(
            title=f"Good news! No recalls or quality issues found in the past week!"
        )
else:
    results = subreddit.submit(
        title=f"Here's a list of posts referencing pet food recalls or quality issues - {datetime.date.today()}", selftext=search_results
    )

print(f"Posted to: {results.url}")