'use client'

import { useEffect, useState } from 'react'
import axios from 'axios'

interface Job {
  id: number
  type: string
  status: string
  progress: number
  total: number
  completed: number
  error_message: string | null
  created_at: string
}

export default function JobsPage() {
  const [jobs, setJobs] = useState<Job[]>([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchJobs()
    const interval = setInterval(fetchJobs, 3000)
    return () => clearInterval(interval)
  }, [])

  const fetchJobs = async () => {
    try {
      const response = await axios.get('http://localhost:8000/api/jobs')
      setJobs(response.data)
    } catch (error) {
      console.error('Error fetching jobs:', error)
    } finally {
      setLoading(false)
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800'
      case 'running':
        return 'bg-blue-100 text-blue-800'
      case 'failed':
        return 'bg-red-100 text-red-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  return (
    <div className="p-8 ml-64">
      <h1 className="text-3xl font-bold text-orange-500 mb-6">Công việc</h1>

      {jobs.length === 0 ? (
        <p className="text-gray-500">Chưa có công việc nào.</p>
      ) : (
        <div className="space-y-4">
          {jobs.map(job => (
            <div
              key={job.id}
              className="p-4 border border-gray-300 rounded-lg"
            >
              <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold">{job.type}</h3>
                <span className={`px-3 py-1 rounded-full text-sm font-medium ${getStatusColor(job.status)}`}>
                  {job.status}
                </span>
              </div>

              <div className="mb-2">
                <div className="flex justify-between text-sm text-gray-600 mb-1">
                  <span>Tiến trình</span>
                  <span>{job.completed}/{job.total}</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-orange-500 h-2 rounded-full transition-all"
                    style={{ width: `${job.progress}%` }}
                  ></div>
                </div>
              </div>

              {job.error_message && (
                <p className="text-sm text-red-600 mt-2">{job.error_message}</p>
              )}

              <p className="text-xs text-gray-500 mt-2">
                {new Date(job.created_at).toLocaleString('vi-VN')}
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
