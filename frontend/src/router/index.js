import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/authStore'

const routes = [
  { path: '/',         redirect: '/dashboard' },
  { path: '/login',    component: () => import('../views/LoginView.vue'),       meta: { guest: true } },
  { path: '/register', component: () => import('../views/RegisterView.vue'),    meta: { guest: true } },
  { path: '/dashboard',component: () => import('../views/DashboardView.vue'),   meta: { requiresAuth: true } },
  { path: '/doctor',   component: () => import('../views/DoctorDashboard.vue'), meta: { requiresAuth: true } },
  { path: '/patient',  component: () => import('../views/PatientDashboard.vue'),meta: { requiresAuth: true } },
  { path: '/admin',    component: () => import('../views/AdminDashboard.vue'),  meta: { requiresAuth: true } },
  { path: '/video/:appointmentId', component: () => import('../views/VideoConsultation.vue'), meta: { requiresAuth: true } },
]

const router = createRouter({ history: createWebHistory(), routes })

router.beforeEach(async (to, from, next) => {
  const auth = useAuthStore()

  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return next('/login')
  }
  if (to.meta.guest && auth.isAuthenticated) {
    return next('/dashboard')
  }
  if (auth.isAuthenticated && !auth.user) {
    await auth.fetchMe()
  }
  next()
})

export default router
