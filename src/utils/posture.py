class Posture:
    @staticmethod
    def detect(state):
        ext = state['extended_fingers']
        pinch = state['pinched_with_thumb']
        mov = state['movement']

        if len(ext) == 0:
            return 'FIST'

        if len(ext) == 2 and 'THUMB' in ext and 'INDEX' in ext:
            return 'L_SHAPE'

        if len(ext) >= 3 and not pinch:
            if mov == 'LEFT':
                return 'SWIPE_LEFT'
            elif mov == 'RIGHT':
                return 'SWIPE_RIGHT'
            elif mov == 'UP':
                return 'SWIPE_UP'
            elif mov == 'DOWN':
                return 'SWIPE_DOWN'
            elif len(ext) >= 4:
                return 'PALM'

        return None
