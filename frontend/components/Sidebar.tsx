'use client'

import Link from 'next/link'
import { usePathname } from 'next/navigation'

export default function Sidebar() {
  const pathname = usePathname()

  const navItems = [
    { label: 'Thể loại', href: '/categories', icon: '📚' },
    { label: 'Truyện', href: '/stories', icon: '📖' },
    { label: 'Công việc', href: '/jobs', icon: '⚙️' },
  ]

  const isActive = (href: string) => {
    return pathname === href
  }

  return (
    <aside className="w-64 sidebar h-screen fixed left-0 top-0 p-6">
      <div className="mb-10">
        <h1 className="text-2xl font-bold text-orange-500">Crawl Portal</h1>
        <p className="text-sm text-gray-500">Content Management</p>
      </div>

      <nav className="space-y-2">
        {navItems.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${
              isActive(item.href)
                ? 'bg-orange-100 text-orange-600 font-semibold'
                : 'text-gray-700 hover:bg-gray-100'
            }`}
          >
            <span className="text-xl">{item.icon}</span>
            <span>{item.label}</span>
          </Link>
        ))}
      </nav>

      <div className="absolute bottom-6 left-6 right-6">
        <button
          onClick={() => {
            localStorage.removeItem('token')
            window.location.href = '/'
          }}
          className="w-full btn-secondary"
        >
          Đăng xuất
        </button>
      </div>
    </aside>
  )
}
