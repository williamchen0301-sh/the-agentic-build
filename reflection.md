# How far did the agent get?
The agent mostly implemented my spec and has passed all the acceptance criteria on the first try.

# Where did you intervene?
In phase 2, I stepped in when Copilot asked for permissions to create files and virtual environments. 

# How useful was the AI review? 
The AI review wasn’t very useful and didn’t catch subtle problems in the design of the program. However, the AI review is indeed correct, and no judgmental mistakes are being made there. In the first version of the questions.json file, there is only 1 answer for the multiple-response questions, and AI didn’t catch that.

# Spec quality → output quality:
The spec wasn’t really clear about how the multiple-response questions and the multiple-choice questions are supposed to act differently. Also, though the spec indicated the quiz not to be case sensitive, the output from AI is only case insensitive on multiple-choice questions, but not on the others. There is a need to indicate the very details for this particular design for AI.

# When would you use this workflow?
Using plan-delegate-review seems to allow the user to better designate the code design of the program output by AI. In a conversational back-and-forth workflow, AI often outputs programs that work but don’t really follow the specific requirements of code design, such as where and how to store data and share it across different modules. Therefore, in collaboration with others or working on a large project, the plain-delegate-review seems to generate more consistent code than the back-and-forth method. However, I must say that the review by AI really isn’t very useful. I get much more information by just playing with the program myself.
