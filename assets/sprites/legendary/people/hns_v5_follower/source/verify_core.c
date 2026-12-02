#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include "gfx.h"
#include "util.h"
int main(int argc,char **argv){
 if(argc!=3)return 2;
 struct Image im={0};int size;
 im.width=192;im.height=32;im.bitDepth=4;
 im.pixels=ReadWholeFile(argv[1],&size);
 if(size!=3072)return 3;
 WriteTileImage(argv[2],NUM_TILES_ERROR,0,4,4,&im,false);
 free(im.pixels); return 0;
}
