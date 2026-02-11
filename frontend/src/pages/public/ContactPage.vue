<template>
  <q-page class="q-pa-lg">
    <div style="max-width: 1200px; margin: 0 auto;">
      <div class="text-center q-mb-xl">
        <h2 class="section-title">Contact Us</h2>
        <p class="section-subtitle">Get in touch with Oxygen Fitness Studio</p>
      </div>

      <div class="row q-col-gutter-xl">
        <!-- Contact Info -->
        <div class="col-12 col-md-6">
          <q-card class="q-pa-lg" style="border-radius: 16px;">
            <div class="text-h5 text-weight-bold q-mb-lg">Get in Touch</div>

            <q-list>
              <q-item>
                <q-item-section avatar>
                  <q-icon name="mdi-map-marker" color="primary" size="md" />
                </q-item-section>
                <q-item-section>
                  <q-item-label class="text-weight-bold">Address</q-item-label>
                  <q-item-label caption>123 Fitness Street, Anna Nagar, Chennai - 600040</q-item-label>
                </q-item-section>
              </q-item>

              <q-item>
                <q-item-section avatar>
                  <q-icon name="mdi-phone" color="primary" size="md" />
                </q-item-section>
                <q-item-section>
                  <q-item-label class="text-weight-bold">Phone</q-item-label>
                  <q-item-label caption>+91 98765 43210</q-item-label>
                </q-item-section>
              </q-item>

              <q-item>
                <q-item-section avatar>
                  <q-icon name="mdi-email" color="primary" size="md" />
                </q-item-section>
                <q-item-section>
                  <q-item-label class="text-weight-bold">Email</q-item-label>
                  <q-item-label caption>info@oxygenfitness.com</q-item-label>
                </q-item-section>
              </q-item>

              <q-item>
                <q-item-section avatar>
                  <q-icon name="mdi-clock" color="primary" size="md" />
                </q-item-section>
                <q-item-section>
                  <q-item-label class="text-weight-bold">Working Hours</q-item-label>
                  <q-item-label caption>Monday - Saturday: 5:00 AM - 11:00 PM</q-item-label>
                  <q-item-label caption>Sunday: 6:00 AM - 10:00 PM</q-item-label>
                </q-item-section>
              </q-item>
            </q-list>

            <q-separator class="q-my-md" />

            <div class="text-h6 q-mb-sm">Follow Us</div>
            <div class="row q-gutter-sm">
              <q-btn round flat icon="mdi-facebook" color="primary" />
              <q-btn round flat icon="mdi-instagram" color="primary" />
              <q-btn round flat icon="mdi-youtube" color="primary" />
              <q-btn round flat icon="mdi-twitter" color="primary" />
            </div>
          </q-card>
        </div>

        <!-- Map -->
        <div class="col-12 col-md-6">
          <q-card style="border-radius: 16px; overflow: hidden; height: 100%; min-height: 400px;">
            <iframe
              src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3886.0!2d80.2!3d13.08!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zMTPCsDA0JzQ4LjAiTiA4MMKwMTInMDAuMCJF!5e0!3m2!1sen!2sin!4v1"
              width="100%"
              height="100%"
              style="border:0; min-height: 400px;"
              allowfullscreen=""
              loading="lazy"
            ></iframe>
          </q-card>
        </div>
      </div>
    </div>
  </q-page>
</template>

<script>
import { defineComponent } from 'vue'

export default defineComponent({
  name: 'ContactPage',
})
</script>
