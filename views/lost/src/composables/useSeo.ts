import { onMounted, watch } from 'vue'
import { useI18n } from 'vue-i18n'

interface SeoOptions {
  title?: string
  description?: string
  keywords?: string
  image?: string
  type?: string
  noIndex?: boolean
}

export function useSeo(options: SeoOptions = {}) {
  const { locale } = useI18n()

  const baseUrl = 'https://lost-in-sudan.online'
  const defaultTitle = 'Lost | مفقود - Find Missing Persons in Sudan'
  const defaultDescription = 'Humanitarian platform using face recognition technology to reunite families separated by conflict in Sudan. Browse reports freely. Help find missing persons.'
  const defaultImage = `${baseUrl}/og-image.jpg`

  const title = options.title || defaultTitle
  const description = options.description || defaultDescription
  const image = options.image || defaultImage
  const type = options.type || 'website'

  const updateMetaTags = () => {
    // Update document title
    document.title = title

    // Update HTML lang and dir attributes
    document.documentElement.lang = locale.value
    document.documentElement.dir = locale.value === 'ar' ? 'rtl' : 'ltr'

    // Helper to update or create meta tag
    const setMetaTag = (selector: string, content: string) => {
      let element = document.querySelector(selector) as HTMLMetaElement
      if (!element) {
        element = document.createElement('meta')
        const parts = selector.replace(/[\[\]]/g, '').split('=')
        if (parts[0] && parts[1]) {
          const attr = parts[0]
          const value = parts[1].replace(/['"]/g, '')
          element.setAttribute(attr, value)
        }
        document.head.appendChild(element)
      }
      element.content = content
    }

    // Update meta tags
    setMetaTag('[name="description"]', description)
    if (options.keywords) {
      setMetaTag('[name="keywords"]', options.keywords)
    }
    if (options.noIndex) {
      setMetaTag('[name="robots"]', 'noindex, nofollow')
    }

    // Open Graph
    setMetaTag('[property="og:title"]', title)
    setMetaTag('[property="og:description"]', description)
    setMetaTag('[property="og:image"]', image)
    setMetaTag('[property="og:type"]', type)
    setMetaTag('[property="og:locale"]', locale.value === 'ar' ? 'ar_SD' : 'en_US')

    // Twitter
    setMetaTag('[name="twitter:title"]', title)
    setMetaTag('[name="twitter:description"]', description)
    setMetaTag('[name="twitter:image"]', image)
  }

  onMounted(() => {
    updateMetaTags()
  })

  // Watch for locale changes
  watch(locale, () => {
    updateMetaTags()
  })

  return {
    updateMetaTags,
  }
}
