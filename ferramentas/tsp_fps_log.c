#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

__asm__(".symver dlopen,dlopen@GLIBC_2.17");
__asm__(".symver dlsym,dlsym@GLIBC_2.17");

typedef void *EGLDisplay;
typedef void *EGLSurface;
typedef unsigned int EGLBoolean;
typedef EGLBoolean (*eglSwapBuffers_fn)(EGLDisplay, EGLSurface);
typedef void (*sdl_swap_fn)(void *);

static eglSwapBuffers_fn real_egl_swap = NULL;
static sdl_swap_fn real_sdl_swap = NULL;
static FILE *fps_fp = NULL;
static struct timespec t_start, t_last;
static unsigned long frames_sec = 0;
static unsigned long total_frames = 0;
static unsigned long samples = 0;
static double min_fps = 9999.0;
static double max_fps = 0.0;
static int using_sdl_swap = 0;

__attribute__((constructor))
static void init_logger(void) {
    if (fps_fp) return;
    const char *path = getenv("TSP_FPS_LOG");
    if (path && path[0]) {
        fps_fp = fopen(path, "w");
        if (fps_fp) {
            setvbuf(fps_fp, NULL, _IOLBF, 0);
            time_t now_wall = time(NULL);
            struct tm *tm_info = localtime(&now_wall);
            char tbuf[32] = "unknown";
            if (tm_info) strftime(tbuf, sizeof(tbuf), "%Y-%m-%d %H:%M:%S", tm_info);
            fprintf(fps_fp, "# TSP FPS Logger loaded | started_at=%s\n", tbuf);
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t_start);
    t_last = t_start;
}

__attribute__((destructor))
static void finish_logger(void) {
    if (!fps_fp) return;
    if (samples > 0) {
        struct timespec now;
        clock_gettime(CLOCK_MONOTONIC, &now);
        double total_dt = (now.tv_sec - t_start.tv_sec) + (now.tv_nsec - t_start.tv_nsec) * 1e-9;
        double avg = (total_dt > 0.0) ? ((double)total_frames / total_dt) : 0.0;
        time_t now_wall = time(NULL);
        struct tm *tm_info = localtime(&now_wall);
        char tbuf[32] = "unknown";
        if (tm_info) strftime(tbuf, sizeof(tbuf), "%Y-%m-%d %H:%M:%S", tm_info);
        fprintf(fps_fp, "[summary] finished_at=%s samples=%lu avg=%.1f min=%.1f max=%.1f\n",
                tbuf, samples, avg, min_fps, max_fps);
    }
    fclose(fps_fp);
    fps_fp = NULL;
}

static void record_frame(void) {
    if (!fps_fp) return;
    frames_sec++;
    total_frames++;
    struct timespec now;
    clock_gettime(CLOCK_MONOTONIC, &now);
    double dt = (now.tv_sec - t_last.tv_sec) + (now.tv_nsec - t_last.tv_nsec) * 1e-9;
    if (dt >= 1.0) {
        double fps = (double)frames_sec / dt;
        if (fps < min_fps) min_fps = fps;
        if (fps > max_fps) max_fps = fps;
        samples++;
        fprintf(fps_fp, "[fps] %.1f\n", fps);
        frames_sec = 0;
        t_last = now;
    }
}

void SDL_GL_SwapWindow(void *window) {
    if (!real_sdl_swap) {
        real_sdl_swap = (sdl_swap_fn)dlsym(RTLD_NEXT, "SDL_GL_SwapWindow");
        if (!real_sdl_swap) {
            void *h = dlopen("libSDL2-2.0.so.0", RTLD_LAZY | RTLD_GLOBAL);
            if (h) real_sdl_swap = (sdl_swap_fn)dlsym(h, "SDL_GL_SwapWindow");
        }
    }
    if (!using_sdl_swap) {
        using_sdl_swap = 1;
        if (fps_fp) fprintf(fps_fp, "# hook=SDL_GL_SwapWindow\n");
    }
    if (real_sdl_swap) real_sdl_swap(window);
    record_frame();
}

EGLBoolean eglSwapBuffers(EGLDisplay dpy, EGLSurface surface) {
    if (!real_egl_swap) {
        real_egl_swap = (eglSwapBuffers_fn)dlsym(RTLD_NEXT, "eglSwapBuffers");
        if (!real_egl_swap) {
            void *h = dlopen("libEGL.so", RTLD_LAZY | RTLD_GLOBAL);
            if (!h) h = dlopen("libEGL.so.1", RTLD_LAZY | RTLD_GLOBAL);
            if (h) real_egl_swap = (eglSwapBuffers_fn)dlsym(h, "eglSwapBuffers");
        }
    }
    EGLBoolean ret = real_egl_swap ? real_egl_swap(dpy, surface) : 0;
    if (!using_sdl_swap) {
        record_frame();
    }
    return ret;
}
