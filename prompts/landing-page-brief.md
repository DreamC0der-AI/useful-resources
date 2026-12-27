---
title: Five-question brief before building a page
group: web-design
use_when: asked to build a landing page, dashboard or app screen without a clear style brief
source: design-anti-slop
original_title: Pre-generation brief enforcer
author: Prathamesh Agrawal (MIT)
edited: shortened, and references to the skill's other files removed
---

Before writing any code, get enough detail that the page cannot come out generic. Ask these five questions in one message. Skip any the user has already answered.

1. **Typography.** What should the type feel like? Accept a site to echo, a named display font, or a pairing rule such as "serif headline, sans body". If the user is stuck, ask for one site they would be happy to echo, even a competitor's.
2. **Color.** Is there a brand color or palette? If not, agree on one named accent that means something for the brand, category or mood, with everything else neutral. A list of banned colors alone is not enough.
3. **Structure.** Which site or look should this not resemble? Which one would they be glad it resembled, even loosely, in any category?
4. **Claim.** What is the one specific thing this page says? Finish the sentence: "The thing that makes us different is ____."
5. **Real content.** What is the most concrete piece of the product to show? Name one real record, ticket, order or row, with its fields and values. "A dashboard" is not an answer.

Then write the brief back in five lines and ask for a yes or changes:

- Typography: ...
- Color: ...
- Avoid / aim for: ...
- Claim: ...
- Real content: ...

Follow the confirmed brief in every later step, and keep it as a comment at the top of the main file.

Rules:
- If the user has no real claim yet, do not invent one like "Build the future of X". Leave the headline empty with the comment `<!-- claim pending -->` and tell the user it is empty on purpose.
- Do not add brand rules the user did not give. "Blue" does not mean "deep navy with coral".
- Do not ask more than these five, and do not lecture.
- Match the effort to the stakes. For an internal tool, ask only questions 4 and 5.
- If the user wants a quick mock without questions, build it. Commit to one direction: one named accent that is neither indigo nor plain gray, a clear type hierarchy, one concrete piece of content and one call to action. State those choices, and offer the five questions afterwards.

After building, name three specific things the user should see if the brief was followed: the type choice, the real content, and the structural choice.
