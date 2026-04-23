'use client'

import { useState } from 'react'

export default function StoriesPage() {
  const [selected, setSelected] = useState<number[]>([])

  return (
    <div className="p-8 ml-64">
      <h1 className="text-3xl font-bold text-orange-500 mb-6">Truyện</h1>

      <div className="bg-blue-50 border border-blue-300 rounded-lg p-4 text-blue-700">
        <p>Hãy chọn thể loại trên trang "Thể loại truyện" để xem truyện.</p>
      </div>
    </div>
  )
}
