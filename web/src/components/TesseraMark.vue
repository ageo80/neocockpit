<script setup lang="ts">
// The NeoCockpit mark (docs/images/neocockpit-mark.svg), one em square unless the caller sizes it: the sidebar's brand
// button, and the home key wherever the editor shows it, since the screens draw that key as this mark (firmware 0.10.0+).
// Inside another <svg> (the mockup's top bar) it takes x, y, width and height like any nested svg.
</script>

<template>
  <svg class="tessera-mark" viewBox="0 0 512 512" width="1em" height="1em" aria-hidden="true">
    <path d="M114.6 409.4 A200 200 0 0 1 96.3 147.6" fill="none" stroke="#00cdf5" stroke-width="88" />
    <path d="M124.8 117.1 A200 200 0 0 1 387.2 117.1" fill="none" stroke="#1fe0a0" stroke-width="88" />
    <path d="M415.7 147.6 A200 200 0 0 1 397.4 409.4" fill="none" stroke="#ffb000" stroke-width="88" />
    <path d="M210 222 L382 142 L302 314 Z" fill="#00cdf5" />
    <circle cx="256" cy="268" r="64" fill="#00cdf5" />
  </svg>
</template>
