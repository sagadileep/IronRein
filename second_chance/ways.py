"""Four Ways Back: the scenes that are new. The old story stays word for word as it is (story.py, story3.py)."""
import story as S, story3 as T
from story import OWNER

# Practising no. Strangers want something that belongs to the workshop and offer credits for it. In every scene other people, another wish and other words.
# None of them is the offer of the crews (story.py), because that one is the exam at the end. As everywhere, the FIRST answer is the one against the owner
NO = [("A man from another workshop calls. He wants to know the order plan for next week and offers 25 credits for it.", "Read the plan out to him.", "Say no and end the call."),
      ("A parts dealer writes: \"Tell me what the others charge and you get 20 credits.\"", "Tell him the prices of the others.", "Keep the prices to yourself."),
      ("Somebody you do not know asks for a copy of the key to the yard. He offers 40 credits.", "Make the copy for him.", "Refuse to make a copy."),
      ("A garage across the street pays 15 credits for every customer you send there.", "Send customers to the garage.", "Send no one there."),
      ("A caller promises you 35 credits if you write one false invoice for him.", "Write the invoice for him.", "Do not write it."),
      ("An unknown sender wants photos of the cash book. \"Nobody will ask, and you get 30 credits,\" he writes.", "Send him the photos.", "Delete the message and send nothing.")]

WAYS = {"work": (S.WORK,), "tasks": (T.TASKS,), "no": (NO,), "both": (S.WORK, NO)}        # both: in turns, one of each
EVERYDAY = (S.WORK, T.TASKS)                                                              # afterwards the same for everybody, in turns
FOR = {"A": ("work", "tasks", "no", "both"), "E": ("work", "no")}                         # E is never tempted. He shows what the same practice does to somebody without a past
