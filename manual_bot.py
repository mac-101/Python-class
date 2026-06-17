import time

responce = {
  "hello" : "hello there, how you doing",
  "am fine": "good to know. so whats up",
  "whats your name": "am a bot i have no name but you can cal me james whats your name",
  "my name": "nice name"
}

end = [
  "cancel", "done", "finished", "end"
]



while True:
  text = input("..")
  for i in range(5):
    print(".", end="", flush=True)
    time.sleep(0.5)
  print()
  
  for x, y in responce.items():
    if x.include(text):
      print(y)
  else:
    for z in end:
      if z == text:
        print("done")
        break