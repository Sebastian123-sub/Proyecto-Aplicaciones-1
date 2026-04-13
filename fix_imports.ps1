$content = Get-Content -Path 'frontend/src/App.jsx' -Raw
$newImports = @"
import { useState, useRef, useEffect, useCallback } from 'react'
import axios from 'axios'
import {
  Upload, BarChart, TrendingUp, Lightbulb, X, Send, FileText,
  Download, Bot, Settings, Database, Activity, MessageCircle,
  HelpCircle, Sparkles, Zap, ChevronRight,
  Mic, MicOff, Image, Paperclip, FileSpreadsheet, RefreshCw, Pencil, Minus,
  Copy, Check, Search, Clock, Moon, Sun, Shield, Keyboard, Hash, Type, Calendar,
  Share2, Mail, ExternalLink, Heart
} from 'lucide-react'
"@
$content = $content -replace 'import \{[\s\S]*?\} from ''lucide-react''', $newImports
Set-Content -Path 'frontend/src/App.jsx' -Value $content -Encoding utf8
