'use client'

import { useEffect, useState } from 'react'
import axios from 'axios'

interface LogEntry {
  idx: number
  title: string
  category_id: number
  url: string
}

interface Job {
  id: number
  type: string
  status: string
  progress: number
  total_items: number
  processed_items: number
  current_item: string | null
  logs_json: string | null
  error_message: string | null
  created_at: string
  updated_at: string
  completed_at: string | null
}

export default function JobsPage() {
  const [jobs, setJobs] = useState<Job[]>([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchJobs()
    const interval = setInterval(fetchJobs, 1000)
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
      case 'done':
        return 'bg-green-100 text-green-800'
      case 'running':
        return 'bg-blue-100 text-blue-800'
      case 'failed':
        return 'bg-red-100 text-red-800'
      case 'pending':
        return 'bg-yellow-100 text-yellow-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  const getStatusLabel = (status: string) => {
    const labels: { [key: string]: string } = {
      done: 'Hoàn thành',
      running: 'Đang chạy',
      failed: 'Thất bại',
      pending: 'Chờ xử lý'
    }
    return labels[status] || status
  }

  const parseLogs = (logsJson: string | null): LogEntry[] => {
    if (!logsJson) return []
    try {
      return JSON.parse(logsJson)
    } catch {
      return []
    }
  }

  return (
    <div className="p-8 ml-64">
      <h1 className="text-3xl font-bold text-orange-500 mb-8">Công việc Crawl</h1>

      {jobs.length === 0 ? (
        <div className="bg-blue-50 border border-blue-300 rounded-lg p-6 text-blue-700">
          <p className="text-center">Chưa có công việc nào. Bắt đầu một công việc từ trang "Thể loại" hoặc "Truyện".</p>
        </div>
      ) : (
        <div className="space-y-6">
          {jobs.map((job) => {
            const logs = parseLogs(job.logs_json)
            const progressPercent = Math.round(job.progress)

            return (
              <div
                key={job.id}
                className="bg-white border border-gray-300 rounded-lg p-6 shadow-sm"
              >
                {/* Header */}
                <div className="flex items-center justify-between mb-4">
                  <div>
                    <h2 className="text-xl font-bold text-gray-800">Công việc #{job.id}</h2>
                    <p className="text-sm text-gray-500">
                      {new Date(job.created_at).toLocaleString('vi-VN')}
                    </p>
                  </div>
                  <span className={`px-4 py-2 rounded-full text-sm font-semibold ${getStatusColor(job.status)}`}>
                    {getStatusLabel(job.status)}
                  </span>
                </div>

                {/* Progress Section */}
                <div className="mb-6">
                  <div className="flex justify-between items-center mb-3">
                    <div>
                      <p className="text-lg font-semibold text-gray-800">
                        Đã xử lý: <span className="text-orange-500">{job.processed_items}/{job.total_items}</span>
                      </p>
                      <p className="text-sm text-gray-600">Tiến độ: {progressPercent}%</p>
                    </div>
                  </div>

                  {/* Progress Bar */}
                  <div className="w-full bg-gray-200 rounded-full h-4 overflow-hidden">
                    <div
                      className="bg-gradient-to-r from-orange-400 to-orange-600 h-4 rounded-full transition-all duration-300 ease-out"
                      style={{ width: `${job.progress}%` }}
                    />
                  </div>
                </div>

                {/* Current Item */}
                {job.current_item && (
                  <div className="mb-6 p-4 bg-orange-50 border border-orange-200 rounded-lg">
                    <p className="text-sm text-gray-600 mb-1">Đang crawl:</p>
                    <p className="text-lg font-semibold text-orange-600 truncate">
                      {job.current_item}
                    </p>
                  </div>
                )}

                {/* Error Message */}
                {job.error_message && (
                  <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
                    <p className="text-sm font-semibold text-red-600 mb-1">Lỗi:</p>
                    <p className="text-sm text-red-600">{job.error_message}</p>
                  </div>
                )}

                {/* Logs Section */}
                {logs.length > 0 && (
                  <div className="mt-6">
                    <h3 className="text-sm font-semibold text-gray-700 mb-3">
                      Lịch sử xử lý ({logs.length} truyện gần nhất)
                    </h3>
                    <div className="bg-gray-50 border border-gray-300 rounded-lg overflow-hidden">
                      <div className="max-h-48 overflow-y-auto">
                        <table className="w-full text-sm">
                          <thead className="bg-gray-200 sticky top-0">
                            <tr>
                              <th className="px-4 py-2 text-left font-semibold text-gray-700 w-12">#</th>
                              <th className="px-4 py-2 text-left font-semibold text-gray-700">Tên truyện</th>
                              <th className="px-4 py-2 text-left font-semibold text-gray-700 w-20">Category</th>
                            </tr>
                          </thead>
                          <tbody>
                            {logs.map((log, idx) => (
                              <tr
                                key={idx}
                                className={`border-t border-gray-300 hover:bg-orange-50 transition-colors ${
                                  idx % 2 === 0 ? 'bg-white' : 'bg-gray-50'
                                }`}
                              >
                                <td className="px-4 py-2 text-gray-600 font-medium">{log.idx}</td>
                                <td className="px-4 py-2 truncate text-gray-800">{log.title}</td>
                                <td className="px-4 py-2 text-gray-600 text-right">{log.category_id}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    </div>
                  </div>
                )}

                {/* Completion Info */}
                {job.completed_at && (
                  <div className="mt-6 pt-4 border-t border-gray-300">
                    <p className="text-xs text-gray-500">
                      Hoàn thành lúc: {new Date(job.completed_at).toLocaleString('vi-VN')}
                    </p>
                  </div>
                )}
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}
