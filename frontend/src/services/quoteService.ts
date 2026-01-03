/** Quote API service */
import axios from 'axios'
import type { QuoteRequest, QuoteResponse } from '../types/quote'

const apiClient = axios.create({
  baseURL: '/v1',
  headers: {
    'Content-Type': 'application/json'
  },
  timeout: 30000  // 30 second timeout
})

export const quoteService = {
  async createQuote(request: QuoteRequest): Promise<QuoteResponse> {
    try {
      console.log('Sending quote request:', request)
      const response = await apiClient.post<QuoteResponse>('/quotes', request)
      console.log('Quote response received:', response.data)
      return response.data
    } catch (error: any) {
      console.error('Quote service error:', error)
      if (error.response) {
        // Server responded with error
        throw new Error(error.response.data?.detail || `Server error: ${error.response.status}`)
      } else if (error.request) {
        // Request made but no response
        throw new Error('No response from server. Is the backend running?')
      } else {
        // Something else happened
        throw error
      }
    }
  },

  async getQuote(quoteId: string): Promise<QuoteResponse> {
    const response = await apiClient.get<QuoteResponse>(`/quotes/${quoteId}`)
    return response.data
  }
}


