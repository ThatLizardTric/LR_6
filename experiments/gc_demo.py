import gc
import weakref

class n:
    def __init__(self, name):
        self.name = name
        self.next = None

gc.disable() # Оставляем только подсчёт ссылок
a = n('A')
b = n('B')
a.next = b
b.next = a

weak_a = weakref.ref(a)
# Удаляем все внешние ссылки
del a, b
print('После del и gc выключен, узел A жив?:', repr(weak_a()))
collected = gc.collect()
print('Собрано объектов при gc.collect():', collected)
print('После gc.collect(), узел A жив?:', repr(weak_a()))