/* Visual QA sample for C syntax & semantic highlighting */
#include <stdint.h>
#include <stdio.h>

#define BUFFER_CAP 256
#define WALL_NORTH 0x01U

typedef struct {
    uint32_t flags;
    int32_t score;
} TileState;

int apply_mask(TileState *tile, uint32_t mask) {
    if (tile == NULL) {
        return -1;
    }
    tile->flags |= (mask & WALL_NORTH);
    tile->score += 10;
    printf("flags=0x%X score=%d\n", tile->flags, tile->score);
    return tile->score;
}
