import keyboard
from win10toast import ToastNotifier

toaster = ToastNotifier()
typed_keys = ""

def on_key_event(event):
    global typed_keys
    
    if event.event_type == keyboard.KEY_DOWN:
        if event.name == 'backspace':
            typed_keys = typed_keys[:-1]
        elif event.name == 'space' or event.name == 'enter':
            typed_keys = ""
        elif len(event.name) == 1:
            typed_keys += event.name
            
        if typed_keys.endswith("gkqlsek"):
            keyboard.send('backspace, backspace, backspace, backspace, backspace, backspace, backspace')
            keyboard.write("합니다")
            typed_keys = ""
            toaster.show_toast("오타 자동 교정", "'하빈다' -> '합니다'", duration=2, threaded=True)
            
        elif typed_keys.endswith("dlqlsek"):
            keyboard.send('backspace, backspace, backspace, backspace, backspace, backspace, backspace')
            keyboard.write("입니다")
            typed_keys = ""
            toaster.show_toast("오타 자동 교정", "'이빈다' -> '입니다'", duration=2, threaded=True)

keyboard.hook(on_key_event)
keyboard.wait()
