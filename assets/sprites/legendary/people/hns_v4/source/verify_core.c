#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>
#include "gfx.h"
#include "util.h"
int main(int argc, char **argv) {
    if (argc == 4 && !strcmp(argv[1], "pal")) {
        struct Palette p = {0}; p.numColors = 16;
        FILE *f = fopen(argv[2], "rb");
        if (!f) return 1;
        for (int i = 0; i < 16; i++) {
            p.colors[i].red = fgetc(f);
            p.colors[i].green = fgetc(f);
            p.colors[i].blue = fgetc(f);
            p.colors[i].alpha = false;
        }
        fclose(f);
        WriteGbaPalette(argv[3], &p);
        return 0;
    }
    if (argc != 9 || strcmp(argv[1], "tile")) return 2;
    struct Image im = {0};
    im.width = atoi(argv[4]); im.height = atoi(argv[5]); im.bitDepth = atoi(argv[6]);
    int size;
    im.pixels = ReadWholeFile(argv[2], &size);
    if (size != im.width * im.height * im.bitDepth / 8) return 3;
    WriteTileImage(argv[3], NUM_TILES_ERROR, 0, atoi(argv[7]), atoi(argv[8]), &im, false);
    free(im.pixels);
    return 0;
}
