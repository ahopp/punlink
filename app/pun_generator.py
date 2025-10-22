"""
PunLink - Pun Generator
Generates punny URL slugs based on themes and categories
"""
import random
from urllib.parse import urlparse


class PunGenerator:
    """Generates puns for URL shortening"""

    # Themed pun categories
    FOOD_PUNS = [
        "taco-bout-it", "lettuce-begin", "olive-you", "nacho-average-link",
        "berry-interesting", "thats-how-i-roll", "pasta-la-vista",
        "you-wanna-pizza-this", "im-on-a-roll", "feeling-grape",
        "orange-you-glad", "ramen-around", "holy-guacamole"
    ]

    TECH_PUNS = [
        "url-be-sorry", "404-pun-not-found", "ctrl-alt-delete-this",
        "have-you-tried-turning-it-off", "no-cap", "git-gud",
        "sudo-make-me", "cached-outside", "byte-me",
        "its-a-feature-not-a-bug", "stack-overflow-amirite",
        "turning-it-off-and-on-again", "rm-rf-my-feelings"
    ]

    DAD_JOKES = [
        "im-not-a-dad-but", "ask-your-mother", "hi-hungry-im-dad",
        "because-i-said-so", "when-i-was-your-age", "back-in-my-day",
        "thats-what-she-said", "im-not-sleeping-just-resting-my-eyes",
        "money-doesnt-grow-on-trees", "were-not-there-yet",
        "this-is-why-we-cant-have-nice-things", "fine-dont-tell-me"
    ]

    GENERAL_PUNS = [
        "link-in-bio", "yeet", "bet", "slay", "main-character-energy",
        "living-my-best-life", "its-giving", "understood-the-assignment",
        "rent-free-in-my-head", "the-vibe-shift", "thats-fire",
        "absolutely-unhinged", "iconic-behavior", "send-tweet"
    ]

    # Easter egg mappings for specific domains
    DOMAIN_EASTER_EGGS = {
        'youtube.com': ['cat-video-incoming', 'procrastination-station', 'definitely-not-rickroll', 'one-more-video'],
        'youtu.be': ['cat-video-incoming', 'procrastination-station', 'definitely-not-rickroll', 'one-more-video'],
        'google.com': ['let-me-google-that', 'just-ask-jeeves', 'yahoo-answers-where-are-you'],
        'stackoverflow.com': ['stack-overflow-more-like-snack-overflow', 'copy-paste-champion', 'marked-as-duplicate'],
        'github.com': ['git-commit-m-fix-stuff', 'push-to-production-yolo', 'works-on-my-machine'],
        'reddit.com': ['front-page-of-internet', 'thanks-for-the-gold-kind-stranger', 'the-narwhal-bacons'],
        'twitter.com': ['hot-take-incoming', 'ratio', 'main-character-today'],
        'x.com': ['formerly-known-as', 'x-marks-the-spot', 'elon-was-here'],
        'linkedin.com': ['thrilled-to-announce', 'thoughts-on-this', 'agree-or-disagree'],
        'docs.google.com': ['thats-what-sheet-said', 'spread-the-sheets', 'excel-lent-pun'],
        'sheets.google.com': ['thats-what-sheet-said', 'spread-the-sheets', 'excel-lent-pun'],
        'netflix.com': ['are-you-still-watching', 'next-episode-loading', 'binge-worthy'],
        'amazon.com': ['add-to-cart-you-know-you-want-to', 'prime-time', 'one-click-regret'],
        'starbucks.com': ['brew-tiful', 'grande-expectations', 'espresso-yourself'],
        'instagram.com': ['influencer-vibes', 'link-in-bio-literally', 'aesthetic-approved'],
        'tiktok.com': ['for-you-page-famous', 'sir-this-is-a-wendys', 'im-baby'],
        'wikipedia.org': ['citation-needed', 'down-the-rabbit-hole', 'not-a-reliable-source'],
        'zoom.us': ['you-are-muted', 'can-you-see-my-screen', 'awkward-silence-loading'],
    }

    @classmethod
    def generate_pun(cls, url: str = None, category: str = None) -> str:
        """
        Generate a punny URL slug

        Args:
            url: Optional URL to check for easter eggs
            category: Optional category (food, tech, dad, general)

        Returns:
            A punny slug string
        """
        # Check for easter eggs first
        if url:
            domain = urlparse(url).netloc.lower().replace('www.', '')
            if domain in cls.DOMAIN_EASTER_EGGS:
                return random.choice(cls.DOMAIN_EASTER_EGGS[domain])

        # Select category
        if category == 'food':
            puns = cls.FOOD_PUNS
        elif category == 'tech':
            puns = cls.TECH_PUNS
        elif category == 'dad':
            puns = cls.DAD_JOKES
        elif category == 'general':
            puns = cls.GENERAL_PUNS
        else:
            # Random category if not specified
            all_puns = cls.FOOD_PUNS + cls.TECH_PUNS + cls.DAD_JOKES + cls.GENERAL_PUNS
            puns = all_puns

        return random.choice(puns)

    @classmethod
    def generate_unique_pun(cls, existing_slugs: set, url: str = None, max_attempts: int = 50) -> str:
        """
        Generate a unique pun that doesn't exist in the database

        Args:
            existing_slugs: Set of already-used slugs
            url: Optional URL to check for easter eggs
            max_attempts: Maximum number of attempts before adding a number

        Returns:
            A unique punny slug
        """
        for attempt in range(max_attempts):
            slug = cls.generate_pun(url)
            if slug not in existing_slugs:
                return slug

        # If we can't find a unique one, add a number
        base_slug = cls.generate_pun(url)
        counter = 1
        while f"{base_slug}-{counter}" in existing_slugs:
            counter += 1
        return f"{base_slug}-{counter}"
