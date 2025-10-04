import pyscreenshot as sc
import time
time.sleep(5)
k=sc.grab()
k.save("screen.png")
k.show()
