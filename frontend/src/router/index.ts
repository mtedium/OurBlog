import { createRouter, createWebHistory } from 'vue-router'

import HomeView from '@/views/HomeView.vue'
import TimelineView from '@/views/TimelineView.vue'
import CategoryView from '@/views/CategoryView.vue'
import MessageView from '@/views/MessageView.vue'
import LoginView from '@/views/LoginView.vue'
import RegisterView from '@/views/RegisterView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/timeline', name: 'timeline', component: TimelineView },
  { path: '/category', name: 'category', component: CategoryView },
  { path: '/message', name: 'message', component: MessageView },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/register', name: 'register', component: RegisterView },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

export default router
