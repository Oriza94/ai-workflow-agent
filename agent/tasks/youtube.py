"""
Content Creator Module (YouTube).

Provides tools for script outlining, topic suggestions,
SEO optimization, and content planning for the
Cosmic Whispers Hindi science channel.

Author: Dr. Oriza Kamboj
"""

from datetime import date


class ContentCreator:
    """Automates YouTube content creation workflows."""

    TOPIC_CATEGORIES = {
        "quantum_mysteries": [
            "Quantum Entanglement: Einstein ne kyu kaha 'Spooky Action at a Distance'?",
            "Schrodinger ki billi: kya billi sach mein zinda aur mri dono ho sakti hai?",
            "Double slit experiment: kya electrons ko pata hai hum dekh rahe hain?",
            "Quantum tunneling: particles deewar ke paar kaise jaate hain?",
            "Heisenberg uncertainty: kya hum kabhi sab kuch jaan sakte hain?"
        ],
        "space_and_cosmos": [
            "Kya time travel sambhav hai? Physics kya kehti hai",
            "Black holes ke andar kya hota hai?",
            "Multiverse theory: kya aur bhi universes hain?",
            "Dark matter aur dark energy: brahmand ka 95% hissa kya hai?",
            "Kya aliens hain? Fermi paradox explained"
        ],
        "scifi_physics": [
            "Ant-Man ka physics: kya insaan sach mein chhota ho sakta hai?",
            "Spider-Man ki wall climbing: van der Waals forces",
            "Thor ki bijli: kya insaan lightning control kar sakta hai?",
            "Iron Man ka arc reactor: kya fusion energy sambhav hai?",
            "Interstellar ka time dilation: Einstein ki theory"
        ],
        "everyday_physics": [
            "Kya bhaari cheezein halki cheezon se jaldi girti hain?",
            "Aap kabhi kisi cheez ko chhoo nahi paate: electron repulsion",
            "Light speed pe kya hota hai?",
            "Agar gravity 5 second ke liye gayab ho jaye?",
            "Kya aapka past abhi bhi exist karta hai? Block Universe"
        ]
    }

    def generate_script_outline(self, topic: str = "Quantum Entanglement",
                                 duration: str = "8") -> str:
        """Generate a YouTube video script outline for Cosmic Whispers."""
        duration = int(duration)

        outline = []
        outline.append(f"{'='*60}")
        outline.append(f"  COSMIC WHISPERS - SCRIPT OUTLINE")
        outline.append(f"  Topic: {topic}")
        outline.append(f"  Duration: ~{duration} minutes")
        outline.append(f"  Language: Hindi (with English technical terms)")
        outline.append(f"  Date: {date.today().isoformat()}")
        outline.append(f"{'='*60}\n")

        hook_time = max(1, duration // 8)
        explain_time = max(2, duration // 3)
        deep_time = max(2, duration // 3)
        conclusion_time = max(1, duration // 6)

        outline.append(f"[0:00 - 0:{hook_time*60:02d}] HOOK ({hook_time} min)")
        outline.append(f"  - Kya aapne kabhi socha hai... [mind-blowing question]")
        outline.append(f"  - Dramatic visual + surprising fact")
        outline.append(f"  - 'Aaj hum samjhenge {topic} ka rahasya...'\n")

        outline.append(f"[0:{hook_time*60:02d} - {hook_time+explain_time}:00] EXPLANATION ({explain_time} min)")
        outline.append(f"  - Simple analogy from everyday life")
        outline.append(f"  - Core concept explained in Hindi")
        outline.append(f"  - Visual/animation description for this section")
        outline.append(f"  - Key equation or principle (show, don't derive)\n")

        outline.append(f"[{hook_time+explain_time}:00 - {hook_time+explain_time+deep_time}:00] DEEP DIVE ({deep_time} min)")
        outline.append(f"  - The interesting twist / counterintuitive result")
        outline.append(f"  - Real-world experiment or evidence")
        outline.append(f"  - 'Lekin asli physics mein...' section")
        outline.append(f"  - Mind-blown moment\n")

        end_start = hook_time + explain_time + deep_time
        outline.append(f"[{end_start}:00 - {duration}:00] CONCLUSION ({conclusion_time} min)")
        outline.append(f"  - Summary: ek line mein concept")
        outline.append(f"  - Thought-provoking question for viewers")
        outline.append(f"  - CTA: 'Comment mein bataye... Like aur Subscribe karein'")
        outline.append(f"  - Cosmic Whispers branding\n")

        outline.append("VISUAL NOTES:")
        outline.append("  - Kling AI animated scenes (10-15 sec each)")
        outline.append("  - ASMR-style realistic B-roll where applicable")
        outline.append("  - No text overlays in animations (add in editing)")
        outline.append(f"\n{'='*60}")

        return "\n".join(outline)

    def suggest_topics(self, category: str = "all") -> str:
        """Suggest video topics by category."""
        output = []
        output.append(f"{'='*60}")
        output.append(f"  COSMIC WHISPERS - TOPIC SUGGESTIONS")
        output.append(f"{'='*60}\n")

        if category == "all":
            categories = self.TOPIC_CATEGORIES
        else:
            categories = {category: self.TOPIC_CATEGORIES.get(category, [])}

        for cat, topics in categories.items():
            output.append(f"  {cat.upper().replace('_', ' ')}:")
            for i, topic in enumerate(topics, 1):
                output.append(f"    {i}. {topic}")
            output.append("")

        output.append(f"{'='*60}")
        return "\n".join(output)

    def create_description(self, title: str = "Video Title",
                           topic: str = "Physics") -> str:
        """Generate SEO-friendly YouTube description and tags."""
        output = []
        output.append(f"{'='*60}")
        output.append(f"  YOUTUBE SEO PACKAGE")
        output.append(f"{'='*60}\n")

        output.append(f"TITLE: {title} | Cosmic Whispers\n")

        output.append("DESCRIPTION:")
        output.append(f"Kya aapne kabhi socha hai {topic} ke baare mein?")
        output.append(f"Is video mein hum samjhenge {topic} ka science.")
        output.append("")
        output.append("Chapters:")
        output.append("0:00 Introduction")
        output.append("0:30 Concept Explained")
        output.append("3:00 The Surprising Truth")
        output.append("5:00 Real Physics")
        output.append("7:00 Conclusion")
        output.append("")
        output.append("#CosmicWhispers #Physics #Science #Hindi #Space")
        output.append(f"#{topic.replace(' ', '')} #BrahmaandKeRahasya")
        output.append("")
        output.append("Follow Cosmic Whispers:")
        output.append("Subscribe: [Channel Link]")
        output.append("")

        output.append("TAGS:")
        base_tags = [
            "cosmic whispers", "physics in hindi", "science in hindi",
            "brahmand", "space science hindi", topic.lower(),
            "quantum physics hindi", "amazing science facts hindi"
        ]
        output.append(", ".join(base_tags))

        output.append(f"\n{'='*60}")
        return "\n".join(output)
