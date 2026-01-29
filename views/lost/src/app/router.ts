import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('@/pages/HomePage.vue'),
  },
  {
    path: '/report/missing',
    name: 'report-missing',
    component: () => import('@/pages/ReportMissingPage.vue'),
  },
  {
    path: '/report/found',
    name: 'report-found',
    component: () => import('@/pages/ReportFoundPage.vue'),
  },
  {
    path: '/submitted/:id',
    name: 'submitted',
    component: () => import('@/pages/ReportSubmittedPage.vue'),
  },
  {
    path: '/missing',
    name: 'browse-missing',
    component: () => import('@/pages/BrowseMissingPage.vue'),
  },
  {
    path: '/found',
    name: 'browse-found',
    component: () => import('@/pages/BrowseFoundPage.vue'),
  },
  {
    path: '/persons/:id',
    name: 'person-detail',
    component: () => import('@/pages/PersonDetailPage.vue'),
  },
  {
    path: '/privacy',
    name: 'privacy',
    component: () => import('@/pages/PrivacyPage.vue'),
  },
  {
    path: '/terms',
    name: 'terms',
    component: () => import('@/pages/TermsPage.vue'),
  },
  {
    path: '/about',
    name: 'about',
    component: () => import('@/pages/AboutPage.vue'),
  },
  {
    path: '/changelog',
    name: 'changelog',
    component: () => import('@/pages/ChangelogPage.vue'),
  },
]

export const router = createRouter({
  history: createWebHistory(),
  routes,
})
