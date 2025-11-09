import moviepy.editor as mpe


def play(clip, tile_order=None, resize_width=None):
    if resize_width is not None:
        clip = clip.resize(width=resize_width)
    if tile_order is not None:
        clip.write_videofile("___tmp.avi", codec="png")
        clip = mpe.VideoFileClip("___tmp.avi")
        clip = mpe.clips_array(tile_order * [tile_order * [clip]])
    return mpe.ipython_display(clip, autoplay=1, loop=1)
