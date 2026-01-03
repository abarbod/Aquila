/** Quote API service */
import axios from 'axios'
import type { QuoteRequest, QuoteResponse } from '../types/quote'

const apiClient = axios.create({
  baseURL: '/v1',
  headers: {
    'Content-Type': 'application/json'
  }
})

export const quoteService = {
  async createQuote(request: QuoteRequest): Promise<QuoteResponse> {
    const response = await apiClient.post<QuoteResponse>('/quotes', request)
    return response.data
  },

  async getQuote(quoteId: string): Promise<QuoteResponse> {
    const response = await apiClient.get<QuoteResponse>(`/quotes/${quoteId}`)
    return response.data
  }
}

