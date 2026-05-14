pos_word = ["good", "happy", "joy", "excellent", "fortunate", "correct", "superior","jolly"]
neg_word = ["bad", "sad", "pain", "terrible", "unfortunate", "wrong", "inferior", "evil"]
message = input("give me a message: ").lower()

pos_count = 0
neg_count = 0

for word in message.split():
    if word in neg_word:
        neg_count+=1
    elif word in pos_word:
        pos_count +=1

if pos_count > neg_count:
    print("positive msg")
elif pos_count < neg_count:
    print("neg msg")
else:
    print("neutual msg")