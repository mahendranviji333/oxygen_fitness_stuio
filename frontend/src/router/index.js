import { route } from 'quasar/wrappers'
import { createRouter, createMemoryHistory, createWebHistory, createWebHashHistory } from 'vue-router'

const routes = [
  // Public Website Routes
  {
    path: '/',
    component: () => import('../layouts/PublicLayout.vue'),
    children: [
      { path: '', name: 'home', component: () => import('../pages/public/HomePage.vue') },
      { path: 'plans', name: 'plans', component: () => import('../pages/public/PlansPage.vue') },
      { path: 'trainers', name: 'trainers', component: () => import('../pages/public/TrainersPage.vue') },
      { path: 'gallery', name: 'gallery', component: () => import('../pages/public/GalleryPage.vue') },
      { path: 'enquiry', name: 'enquiry', component: () => import('../pages/public/EnquiryPage.vue') },
      { path: 'booking', name: 'booking', component: () => import('../pages/public/BookingPage.vue') },
      { path: 'contact', name: 'contact', component: () => import('../pages/public/ContactPage.vue') },
    ],
  },

  // Auth Routes
  {
    path: '/',
    component: () => import('../layouts/AuthLayout.vue'),
    children: [
      { path: 'login', name: 'login', component: () => import('../pages/auth/LoginPage.vue') },
      { path: 'register', name: 'register', component: () => import('../pages/auth/RegisterPage.vue') },
    ],
  },

  // Member Routes
  {
    path: '/member',
    component: () => import('../layouts/MemberLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      { path: '', name: 'member-dashboard', component: () => import('../pages/member/DashboardPage.vue') },
      { path: 'bookings', name: 'member-bookings', component: () => import('../pages/member/BookingsPage.vue') },
      { path: 'attendance', name: 'member-attendance', component: () => import('../pages/member/AttendancePage.vue') },
      { path: 'payments', name: 'member-payments', component: () => import('../pages/member/PaymentsPage.vue') },
      { path: 'profile', name: 'member-profile', component: () => import('../pages/member/ProfilePage.vue') },
    ],
  },

  // Admin Routes
  {
    path: '/admin',
    component: () => import('../layouts/AdminLayout.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
    children: [
      { path: '', name: 'admin-dashboard', component: () => import('../pages/admin/DashboardPage.vue') },
      { path: 'members', name: 'admin-members', component: () => import('../pages/admin/MembersPage.vue') },
      { path: 'trainers', name: 'admin-trainers', component: () => import('../pages/admin/TrainersPage.vue') },
      { path: 'plans', name: 'admin-plans', component: () => import('../pages/admin/PlansPage.vue') },
      { path: 'bookings', name: 'admin-bookings', component: () => import('../pages/admin/BookingsPage.vue') },
      { path: 'attendance', name: 'admin-attendance', component: () => import('../pages/admin/AttendancePage.vue') },
      { path: 'payments', name: 'admin-payments', component: () => import('../pages/admin/PaymentsPage.vue') },
      { path: 'enquiries', name: 'admin-enquiries', component: () => import('../pages/admin/EnquiriesPage.vue') },
      { path: 'gallery', name: 'admin-gallery', component: () => import('../pages/admin/GalleryPage.vue') },
      { path: 'analytics', name: 'admin-analytics', component: () => import('../pages/admin/AnalyticsPage.vue') },
    ],
  },

  // 404
  {
    path: '/:catchAll(.*)*',
    component: () => import('../pages/ErrorNotFound.vue'),
  },
]

export default route(function (/* { store, ssrContext } */) {
  const createHistory = process.env.SERVER
    ? createMemoryHistory
    : (process.env.VUE_ROUTER_MODE === 'history' ? createWebHistory : createWebHashHistory)

  const Router = createRouter({
    scrollBehavior: () => ({ left: 0, top: 0 }),
    routes,
    history: createHistory(process.env.VUE_ROUTER_BASE),
  })

  // Navigation guards
  Router.beforeEach((to, from, next) => {
    const token = localStorage.getItem('access_token')
    const userRole = localStorage.getItem('user_role')

    if (to.meta.requiresAuth && !token) {
      next({ name: 'login', query: { redirect: to.fullPath } })
      return
    }

    if (to.meta.requiresAdmin && userRole !== 'admin' && userRole !== 'staff') {
      next({ name: 'home' })
      return
    }

    next()
  })

  return Router
})
