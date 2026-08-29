"use client";

import { useState, useRef, useEffect } from "react";
import { parsePrompt, analyzeComplete } from "@/services/api";
import { MessageSquare, Send, Sparkles } from "lucide-react";

interface Message {
  role: "user" | "assistant";
  content: string;
}

interface ProgressiveChatProps {
  onComplete: (data: any) => void;
  onLoadingChange: (loading: boolean) => void;
}

const FIELD_QUESTIONS: Record<string, string> = {
  name: "What's your name?",
  age: "How old are you?",
  gender: "What's your gender? (Male/Female/Other)",
  caste: "Which category do you belong to? (General/OBC/SC/ST/EWS)",
  budget: "What's your investment budget (in ₹)?",
  category: "What type of business are you planning? (Dairy/Agriculture/Manufacturing/Services/Food Processing/Retail/Logistics)",
  location: "Which city or location are you planning this business in?",
  time_horizon_years: "What's your time horizon in years? (How long do you plan to run this business?)",
};

export function ProgressiveChat({ onComplete, onLoadingChange }: ProgressiveChatProps) {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content: "Hi! I'll help you analyze your business opportunity. Let's start with some details. What business idea do you have in mind?",
    },
  ]);
  const [input, setInput] = useState("");
  const [isProcessing, setIsProcessing] = useState(false);
  const [collectedData, setCollectedData] = useState<any>({});
  const [missingParams, setMissingParams] = useState<string[]>([]);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    console.log("Messages updated:", messages);
    scrollToBottom();
  }, [messages]);

  const addMessage = (role: "user" | "assistant", content: string) => {
    console.log("addMessage called:", role, content);
    setMessages((prev) => {
      const newMessages = [...prev, { role, content }];
      console.log("New messages array:", newMessages);
      return newMessages;
    });
  };

  const handleSend = async () => {
    if (!input.trim() || isProcessing) return;

    const userMessage = input.trim();
    setInput("");
    addMessage("user", userMessage);
    setIsProcessing(true);
    onLoadingChange(true);

    try {
      // Parse the user's message
      console.log("Sending to parse:", userMessage);
      const parseResult = await parsePrompt(userMessage);
      console.log("Parse result:", parseResult);
      console.log("Current collected data:", collectedData);

      // Update collected data - even if normalized_input is null, extract what we can
      const newData = { ...collectedData };

      // If we got normalized_input with data, use it
      if (parseResult.normalized_input) {
        Object.entries(parseResult.normalized_input).forEach(([key, value]) => {
          if (value !== null && value !== undefined && value !== "User") {
            console.log(`Setting ${key} = ${value}`);
            newData[key] = value;
          }
        });
      }

      // For the first message, extract business category if mentioned
      if (!newData.category && userMessage.toLowerCase().includes('dairy')) {
        newData.category = 'Dairy';
        console.log("Extracted category: Dairy");
      }
      if (!newData.category && userMessage.toLowerCase().includes('agriculture')) {
        newData.category = 'Agriculture';
      }
      if (!newData.category && userMessage.toLowerCase().includes('manufacturing')) {
        newData.category = 'Manufacturing';
      }

      setCollectedData(newData);
      console.log("Updated collected data:", newData);

      // Check what's still missing
      const requiredFields = ["name", "age", "gender", "caste", "budget", "category", "location", "time_horizon_years"];
      const stillMissing = requiredFields.filter((field) => !newData[field]);
      console.log("Still missing:", stillMissing);

      if (stillMissing.length > 0) {
        // Ask for the next missing parameter
        setMissingParams(stillMissing);
        const nextField = stillMissing[0];
        const question = FIELD_QUESTIONS[nextField] || `Please provide your ${nextField}.`;

        console.log("Asking for:", nextField, "Question:", question);

        // Add the message immediately
        addMessage("assistant", question);
        setIsProcessing(false);
        onLoadingChange(false);
      } else {
        // All data collected, run analysis
        console.log("All data collected! Running analysis...");
        addMessage("assistant", "Perfect! I have all the information. Let me analyze your business opportunity...");
        setIsProcessing(false);

        setTimeout(async () => {
          onLoadingChange(true);
          try {
            const analysis = await analyzeComplete(newData);
            onComplete(analysis);
          } catch (err) {
            addMessage("assistant", "Sorry, there was an error analyzing your data. Please try again.");
            console.error(err);
            setIsProcessing(false);
            onLoadingChange(false);
          }
        }, 1500);
      }
    } catch (err) {
      console.error("Error:", err);
      addMessage("assistant", "Sorry, I encountered an error. Please try again.");
      setIsProcessing(false);
      onLoadingChange(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="bg-card rounded-lg border shadow-sm flex flex-col h-[600px]">
      {/* Header */}
      <div className="p-4 border-b flex items-center gap-2">
        <Sparkles className="h-5 w-5 text-primary" />
        <h3 className="font-semibold">AI Business Advisor</h3>
        <span className="ml-auto text-xs text-muted-foreground">
          {Object.keys(collectedData).length} / 8 details collected
        </span>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((message, idx) => (
          <div
            key={idx}
            className={`flex ${message.role === "user" ? "justify-end" : "justify-start"}`}
          >
            <div
              className={`max-w-[80%] rounded-lg px-4 py-2 ${
                message.role === "user"
                  ? "bg-primary text-primary-foreground"
                  : "bg-muted text-foreground"
              }`}
            >
              {message.role === "assistant" && (
                <div className="flex items-center gap-2 mb-1">
                  <MessageSquare className="h-4 w-4" />
                  <span className="text-xs font-semibold">AI Advisor</span>
                </div>
              )}
              <p className="text-sm">{message.content}</p>
            </div>
          </div>
        ))}
        {isProcessing && (
          <div className="flex justify-start">
            <div className="bg-muted rounded-lg px-4 py-2">
              <div className="flex items-center gap-2">
                <MessageSquare className="h-4 w-4" />
                <div className="flex gap-1">
                  <span className="animate-bounce">●</span>
                  <span className="animate-bounce delay-100">●</span>
                  <span className="animate-bounce delay-200">●</span>
                </div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="p-4 border-t">
        <div className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Type your answer..."
            className="flex-1 px-4 py-2 border rounded-lg bg-background focus:outline-none focus:ring-2 focus:ring-primary"
            disabled={isProcessing}
            autoFocus
          />
          <button
            type="button"
            onClick={handleSend}
            disabled={!input.trim() || isProcessing}
            className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <Send className="h-5 w-5" />
          </button>
        </div>
        <p className="text-xs text-muted-foreground mt-2">
          Press Enter to send • I'll guide you through step by step
        </p>
      </div>
    </div>
  );
}
