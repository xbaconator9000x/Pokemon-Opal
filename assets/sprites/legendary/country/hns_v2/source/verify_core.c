// Driver for the pinned upstream H&S gbagfx core, not a reimplementation.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "gfx.h"
#include "jasc_pal.h"
int main(int argc,char **argv) {
 if(argc<4) return 2;
 if(!strcmp(argv[1],"pal")){
   struct Palette p={0};ReadJascPalette(argv[2],&p);WriteGbaPalette(argv[3],&p);return 0;
 }
 if(argc!=9) return 3;
 struct Image i={0};i.width=atoi(argv[4]);i.height=atoi(argv[5]);i.bitDepth=atoi(argv[6]);i.hasPalette=1;
 int length=i.width*i.height*i.bitDepth/8;
 i.pixels=malloc(length);FILE *f=fopen(argv[2],"rb");
 if(!f||fread(i.pixels,1,length,f)!=(size_t)length)return 4;
 fclose(f);WriteTileImage(argv[3],NUM_TILES_ERROR,0,atoi(argv[7]),atoi(argv[8]),&i,0);free(i.pixels);return 0;
}
