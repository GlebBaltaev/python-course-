def superposition(funmod, funseq):
    def superposition(f):
        def s_func(x):
            return funmod(f(x))
        return s_func

    funres = [superposition(f) for f in funseq]
    return funres
    