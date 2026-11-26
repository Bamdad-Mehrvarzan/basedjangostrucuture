class D:
    pass

class C:

    def clean(self):
        print(' I am C Clean')

class B:

    def clean(self):
        print(' I am B Clean')


class A(B, C, D):


    def clean(self):
        super().clean()


a = A()

a.clean()
