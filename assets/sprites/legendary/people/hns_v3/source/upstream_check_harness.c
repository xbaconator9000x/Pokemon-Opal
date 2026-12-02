#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>
#include "gfx.h"
int main(int argc,char **argv){
 if(argc==4&&!strcmp(argv[1],"pal")){struct Palette p={0};FILE*f=fopen(argv[2],"rb");if(!f)return 2;p.numColors=16;for(int i=0;i<16;i++){p.colors[i].red=fgetc(f);p.colors[i].green=fgetc(f);p.colors[i].blue=fgetc(f);p.colors[i].alpha=false;}fclose(f);WriteGbaPalette(argv[3],&p);return 0;}
 if(argc!=8)return 2;struct Image im={0};im.width=atoi(argv[3]);im.height=atoi(argv[4]);im.bitDepth=atoi(argv[5]);int size=im.width*im.height*im.bitDepth/8;im.pixels=malloc(size);FILE*f=fopen(argv[1],"rb");if(!f||fread(im.pixels,1,size,f)!=size)return 3;fclose(f);WriteTileImage(argv[2],NUM_TILES_ERROR,0,atoi(argv[6]),atoi(argv[7]),&im,false);free(im.pixels);return 0;
}
