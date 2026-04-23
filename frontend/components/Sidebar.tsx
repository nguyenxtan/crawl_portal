'use client'

import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { BookOpen, Library, Activity, LogOut } from 'lucide-react'

export default function Sidebar() {
  const pathname = usePathname()

  const navItems = [
    {
      label: 'Thể loại',
      href: '/categories',
      icon: BookOpen
    },
    {
      label: 'Truyện',
      href: '/stories',
      icon: Library
    },
    {
      label: 'Công việc',
      href: '/jobs',
      icon: Activity
    },
  ]

  const isActive = (href: string) => pathname === href

  return (
    <aside className="w-64 sidebar h-screen fixed left-0 top-0 p-6 flex flex-col">
      {/* Logo */}
      <div className="mb-10">
        <h1 className="text-2xl font-bold text-orange-500">Crawl Portal</h1>
        <p className="text-sm text-gray-500">Content Management</p>
      </div>

      {/* Navigation */}
      <nav className="space-y-1 flex-1">
        {navItems.map((item) => {
          const Icon = item.icon
          const active = isActive(item.href)

          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-2 px-4 py-3 rounded-lg transition-all duration-200 ${
                active
                  ? 'bg-orange-100 text-orange-600 font-medium'
                  : 'text-gray-600 hover:text-gray-900 hover:bg-gray-50'
              }`}
            >
              <Icon
                size={20}
                strokeWidth={2}
                className={active ? 'text-orange-500' : 'text-gray-600'}
              />
              <span>{item.label}</span>
            </Link>
          )
        })}
      </nav>

      {/* Logout Button */}
      <button
        onClick={() => {
          localStorage.removeItem('token')
          window.location.href = '/'
        }}
        className="w-full flex items-center justify-center gap-2 px-4 py-3 rounded-lg bg-gray-100 hover:bg-gray-200 text-gray-700 transition-colors duration-200 font-medium"
      >
        <LogOut size={18} strokeWidth={2} />
        Đăng xuất
      </button>
    </aside>
  )
}
