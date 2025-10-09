/**
 * Mock data service for frontend-only demo
 * Provides realistic responses without backend dependencies
 */

const MockDataService = {
  // Mock conversation responses based on keywords
  generateMockResponse: (message, stockData = null) => {
    const lowerMessage = message.toLowerCase();
    
    // Stock-specific responses
    if (stockData) {
      if (lowerMessage.includes('price') || lowerMessage.includes('cost')) {
        return `${stockData.symbol} is currently trading at $${stockData.price}. The price has ${stockData.change >= 0 ? 'increased' : 'decreased'} by ${Math.abs(stockData.change)}% today.`;
      }
      if (lowerMessage.includes('buy') || lowerMessage.includes('invest')) {
        return `Investing in ${stockData.symbol} (${stockData.name}) depends on your risk tolerance and investment goals. At $${stockData.price}, you should consider your portfolio diversification and do thorough research.`;
      }
      if (lowerMessage.includes('company') || lowerMessage.includes('business')) {
        return `${stockData.name} (${stockData.symbol}) is a company in the financial markets. For detailed company information, I'd recommend checking their latest earnings reports and SEC filings.`;
      }
    }
    
    // General conversational responses
    if (lowerMessage.includes('hello') || lowerMessage.includes('hi')) {
      return "Hello! I'm here to help you with information about stocks, trading, and general questions. What would you like to know?";
    }
    
    if (lowerMessage.includes('market') || lowerMessage.includes('stock')) {
      return "The stock market is a fascinating place where companies' shares are bought and sold. Are you interested in learning about specific stocks, market trends, or investment strategies?";
    }
    
    if (lowerMessage.includes('invest') || lowerMessage.includes('money')) {
      return "Investing is a great way to build wealth over time! Key principles include diversification, understanding risk tolerance, and investing for the long term. What aspect of investing interests you most?";
    }
    
    if (lowerMessage.includes('help') || lowerMessage.includes('what')) {
      return "I can help you with stock information, market insights, investment basics, and general questions. I can also provide suggestions for what to ask next. What would you like to explore?";
    }
    
    if (lowerMessage.includes('thank')) {
      return "You're very welcome! I'm glad I could help. Feel free to ask me anything else about stocks, investing, or markets.";
    }
    
    // Default responses with some variety
    const defaultResponses = [
      "That's an interesting question! While I'd love to provide more detailed information, this is a frontend demo showcasing the chat interface. In a full implementation, I'd connect to real financial APIs and databases.",
      "Great question! This demo shows how a financial chatbot might work. In production, I'd access real market data and provide personalized investment insights based on your portfolio and goals.",
      "I appreciate your curiosity! This interface demonstrates how users might interact with an AI financial advisor. The full version would include real-time data, portfolio analysis, and personalized recommendations.",
      "Excellent point! This chatbot interface is designed to show how AI can make financial information more accessible. A complete system would integrate with trading platforms and provide actionable insights.",
    ];
    
    return defaultResponses[Math.floor(Math.random() * defaultResponses.length)];
  },
  
  // Mock suggestions based on context
  generateMockSuggestions: (isFollowUp = false, stockData = null) => {
    if (stockData) {
      return [
        `What's driving ${stockData.symbol}'s performance?`,
        `Should I invest in ${stockData.name}?`,
        `How volatile is ${stockData.symbol}?`
      ];
    }
    
    if (isFollowUp) {
      const followUpSuggestions = [
        "Tell me more about that",
        "What else should I know?", 
        "Any investment tips?",
        "How does that affect my portfolio?",
        "What about risk management?"
      ];
      return this.getRandomItems(followUpSuggestions, 3);
    }
    
    const initialSuggestions = [
      "Tell me about the stock market",
      "How do I start investing?",
      "What are blue chip stocks?",
      "Explain market volatility",
      "What's a good investment strategy?",
      "How do I diversify my portfolio?",
      "What are ETFs?",
      "Should I invest in crypto?",
      "What's the difference between stocks and bonds?",
      "How do I read financial statements?"
    ];
    
    return this.getRandomItems(initialSuggestions, 3);
  },
  
  // Helper to get random items from array
  getRandomItems: (array, count) => {
    const shuffled = [...array].sort(() => 0.5 - Math.random());
    return shuffled.slice(0, count);
  },
  
  // Simulate API delay for realistic UX
  delay: (ms = 500) => new Promise(resolve => setTimeout(resolve, ms))
};

export default MockDataService;