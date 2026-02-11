<template>
  <q-page class="q-pa-lg">
    <div style="max-width: 1200px; margin: 0 auto;">
      <div class="text-center q-mb-xl">
        <h2 class="section-title">Our Gallery</h2>
        <p class="section-subtitle">Take a look inside Oxygen Fitness Studio</p>
      </div>

      <!-- Category Filter -->
      <div class="row justify-center q-mb-lg q-gutter-sm">
        <q-btn
          :flat="selectedCategory !== null"
          :unelevated="selectedCategory === null"
          :color="selectedCategory === null ? 'primary' : 'grey-7'"
          label="All"
          @click="selectedCategory = null"
        />
        <q-btn
          v-for="cat in categories"
          :key="cat.id"
          :flat="selectedCategory !== cat.id"
          :unelevated="selectedCategory === cat.id"
          :color="selectedCategory === cat.id ? 'primary' : 'grey-7'"
          :label="cat.name"
          @click="selectedCategory = cat.id"
        />
      </div>

      <div class="row q-col-gutter-md">
        <div v-for="image in filteredImages" :key="image.id" class="col-12 col-sm-6 col-md-4">
          <q-card flat bordered style="border-radius: 12px; overflow: hidden;">
            <q-img
              :src="image.image || 'https://via.placeholder.com/400x300?text=Gallery'"
              :ratio="4/3"
              class="cursor-pointer"
              @click="openLightbox(image)"
            >
              <div class="absolute-bottom text-subtitle1">{{ image.title }}</div>
            </q-img>
          </q-card>
        </div>
      </div>

      <div v-if="filteredImages.length === 0 && !loading" class="text-center q-pa-xl text-grey-5">
        <q-icon name="mdi-image-off" size="64px" class="q-mb-md" />
        <div class="text-h6">No images in this category</div>
      </div>
    </div>

    <!-- Lightbox Dialog -->
    <q-dialog v-model="lightbox" maximized>
      <q-card dark class="bg-black">
        <q-bar class="bg-transparent">
          <q-space />
          <q-btn flat dense icon="close" color="white" v-close-popup />
        </q-bar>
        <q-card-section class="flex flex-center" style="height: calc(100vh - 50px);">
          <q-img :src="selectedImage?.image" fit="contain" style="max-height: 90vh;" />
        </q-card-section>
      </q-card>
    </q-dialog>
  </q-page>
</template>

<script>
import { defineComponent, ref, computed, onMounted } from 'vue'
import { api } from '../../boot/axios'

export default defineComponent({
  name: 'GalleryPage',

  setup() {
    const categories = ref([])
    const images = ref([])
    const selectedCategory = ref(null)
    const loading = ref(true)
    const lightbox = ref(false)
    const selectedImage = ref(null)

    const filteredImages = computed(() => {
      if (!selectedCategory.value) return images.value
      return images.value.filter(img => img.category === selectedCategory.value)
    })

    const openLightbox = (image) => {
      selectedImage.value = image
      lightbox.value = true
    }

    onMounted(async () => {
      try {
        const [catRes, imgRes] = await Promise.all([
          api.get('/gallery/categories/'),
          api.get('/gallery/images/'),
        ])
        categories.value = catRes.data.results || catRes.data
        images.value = imgRes.data.results || imgRes.data
      } catch (e) {
        console.error(e)
      } finally {
        loading.value = false
      }
    })

    return {
      categories, images, selectedCategory, filteredImages,
      loading, lightbox, selectedImage, openLightbox,
    }
  },
})
</script>
