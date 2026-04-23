'use client'

import { useEffect, useState } from 'react'
import axios from 'axios'

interface Category {
  id: number
  name: string
  slug: string
}

export default function CategoriesPage() {
  const [categories, setCategories] = useState<Category[]>([])
  const [selected, setSelected] = useState<number[]>([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchCategories()
  }, [])

  const fetchCategories = async () => {
    try {
      setLoading(true)
      const response = await axios.get('http://localhost:8000/api/categories')
      setCategories(response.data)
    } catch (error) {
      console.error('Error fetching categories:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleFetchFromSource = async () => {
    try {
      setLoading(true)
      await axios.post('http://localhost:8000/api/categories/fetch')
      await fetchCategories()
    } catch (error) {
      console.error('Error fetching from source:', error)
    } finally {
      setLoading(false)
    }
  }

  const toggleCategory = (id: number) => {
    setSelected(prev =>
      prev.includes(id) ? prev.filter(x => x !== id) : [...prev, id]
    )
  }

  return (
    <div className="p-8 ml-64">
      <h1 className="text-3xl font-bold text-orange-500 mb-6">Thể loại truyện</h1>

      <button
        onClick={handleFetchFromSource}
        disabled={loading}
        className="btn-primary mb-6"
      >
        {loading ? 'Đang tải...' : 'Tải thể loại'}
      </button>

      {categories.length === 0 ? (
        <p className="text-gray-500">Chưa có thể loại nào. Hãy bấm "Tải thể loại" để bắt đầu.</p>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {categories.map(cat => (
            <label
              key={cat.id}
              className="flex items-center p-4 border border-gray-300 rounded-lg hover:bg-orange-50 cursor-pointer"
            >
              <input
                type="checkbox"
                checked={selected.includes(cat.id)}
                onChange={() => toggleCategory(cat.id)}
                className="w-4 h-4 text-orange-500 rounded"
              />
              <span className="ml-3 font-medium">{cat.name}</span>
            </label>
          ))}
        </div>
      )}

      {selected.length > 0 && (
        <div className="mt-8 p-4 bg-orange-50 rounded-lg">
          <p className="text-sm text-orange-600">
            {selected.length} thể loại được chọn
          </p>
        </div>
      )}
    </div>
  )
}
