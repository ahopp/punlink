"""
PunLink - URL Lengthener
Makes URLs absurdly, unnecessarily long
"""
import random


class URLLengthener:
    """Makes URLs ridiculously long instead of short"""

    ADJECTIVES = [
        "absolutely", "extraordinarily", "magnificently", "incredibly",
        "amazingly", "spectacularly", "phenomenally", "tremendously",
        "super", "mega", "ultra", "really-really", "extremely",
        "unbelievably", "mind-blowingly", "stupendously", "gloriously",
        "genuinely", "legitimately", "undeniably", "certifiably",
        "objectively", "scientifically", "mathematically", "definitely"
    ]

    DESCRIPTORS = [
        "most-important", "most-valuable", "most-incredible", "most-amazing",
        "best", "greatest", "finest", "supreme", "ultimate", "premium",
        "top-tier", "world-class", "legendary", "iconic", "epic",
        "monumental", "groundbreaking", "revolutionary", "game-changing",
        "life-altering", "mind-bending", "paradigm-shifting"
    ]

    NOUNS = [
        "website", "link", "page", "destination", "url", "location",
        "internet-address", "web-destination", "digital-location",
        "cyber-space-coordinates", "information-superhighway-exit",
        "world-wide-web-waypoint"
    ]

    ACTIONS = [
        "you-will-ever-visit", "you-will-ever-see", "you-will-ever-click",
        "you-could-possibly-imagine", "known-to-humankind", "in-existence",
        "in-the-entire-universe", "in-all-of-recorded-history",
        "that-has-ever-been-created", "that-you-need-in-your-life"
    ]

    INTENSIFIERS = [
        "seriously", "no-joke", "im-not-kidding", "trust-me",
        "you-wont-regret-it", "promise", "scout's-honor",
        "cross-my-heart", "hand-to-god", "on-my-mothers-grave",
        "i-swear", "believe-me", "take-my-word-for-it"
    ]

    FAKE_DIRECTORIES = [
        ["please", "click", "here"],
        ["thank", "you", "very", "much"],
        ["this", "is", "the", "way"],
        ["keep", "going", "almost", "there"],
        ["yes", "you", "are", "in", "the", "right", "place"],
        ["definitely", "not", "a", "scam"],
        ["legitimate", "business", "link"],
        ["totally", "safe", "to", "click"],
        ["your", "mom", "would", "approve"],
        ["certified", "dank", "content"],
        ["warning", "extremely", "based", "ahead"],
        ["caution", "hot", "takes", "inside"],
    ]

    @classmethod
    def generate_long_url(cls, include_directories: bool = True) -> str:
        """
        Generate an absurdly long URL slug

        Args:
            include_directories: Whether to add fake subdirectories

        Returns:
            A ridiculously long slug
        """
        parts = []

        # Add 2-4 adjectives
        num_adjectives = random.randint(2, 4)
        for _ in range(num_adjectives):
            parts.append(random.choice(cls.ADJECTIVES))

        # Add 1-2 descriptors
        num_descriptors = random.randint(1, 2)
        for _ in range(num_descriptors):
            parts.append(random.choice(cls.DESCRIPTORS))

        # Add a noun
        parts.append(random.choice(cls.NOUNS))

        # Add an action
        parts.append(random.choice(cls.ACTIONS))

        # Add an intensifier (50% chance)
        if random.random() > 0.5:
            parts.append(random.choice(cls.INTENSIFIERS))

        # Build the main slug
        slug = "-".join(parts)

        # Add fake directories (if enabled)
        if include_directories:
            directories = random.choice(cls.FAKE_DIRECTORIES)
            slug = "/".join(directories) + "/" + slug

        return slug

    @classmethod
    def generate_super_long_url(cls) -> str:
        """
        Generate an EXTREMELY long URL with multiple segments

        Returns:
            An extremely verbose slug
        """
        # Generate 2-3 regular long URLs and combine them
        num_segments = random.randint(2, 3)
        segments = []

        for _ in range(num_segments):
            segment_parts = []

            # Each segment has adjectives + descriptor + noun
            for _ in range(random.randint(1, 3)):
                segment_parts.append(random.choice(cls.ADJECTIVES))

            segment_parts.append(random.choice(cls.DESCRIPTORS))
            segment_parts.append(random.choice(cls.NOUNS))

            segments.append("-".join(segment_parts))

        # Add directories
        directories = random.choice(cls.FAKE_DIRECTORIES)

        # Maybe add another set of directories (50% chance)
        if random.random() > 0.5:
            directories = directories + random.choice(cls.FAKE_DIRECTORIES)

        # Add an action at the end
        segments.append(random.choice(cls.ACTIONS))
        segments.append(random.choice(cls.INTENSIFIERS))

        # Combine everything
        main_part = "-".join(segments)
        full_path = "/".join(directories) + "/" + main_part

        return full_path

    @classmethod
    def surprise_me(cls) -> str:
        """
        Randomly pick between different lengths

        Returns:
            A randomly-lengthed slug
        """
        choice = random.random()

        if choice < 0.33:
            # Regular long
            return cls.generate_long_url(include_directories=False)
        elif choice < 0.66:
            # Long with directories
            return cls.generate_long_url(include_directories=True)
        else:
            # SUPER long
            return cls.generate_super_long_url()
