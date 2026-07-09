import { create } from 'zustand'

export const useAppStore = create((set) => ({
  liveData: [],
  assets: [],
  anomalies: [],
  setLiveData: (item) => set((state) => ({ liveData: [item, ...state.liveData].slice(0, 100) })),
  setAssets: (items) => set({ assets: items }),
  setAnomalies: (items) => set({ anomalies: items })
}))