# Features & Capabilities

## Core Features

### 1. Real-Time Market Data

- **Live LTP Updates**: Real-time Last Traded Price updates via Dhan WebSocket
- **Low Latency**: Direct WebSocket connection for minimal delay
- **Multiple Instruments**: Subscribe to multiple option strikes simultaneously
- **Visual Indicators**: Color-coded indicators for active data streams

### 2. Option Chain Display

- **13 Strikes**: 6 OTM + 1 ATM + 6 OTM (both calls and puts)
- **Dynamic ATM Calculation**: Automatically calculates ATM based on spot price
- **Strike Interval**: Configurable strike intervals (default: 50 points)
- **Visual Highlighting**: ATM strike prominently highlighted
- **Responsive Design**: Works on desktop, tablet, and mobile

### 3. Order Management

- **One-Click Trading**: Quick buy/sell buttons for each strike
- **Lot-Based Trading**: Input number of lots (not quantity)
- **Market Orders**: Instant execution at market price
- **Order Validation**: Pre-trade checks before order submission
- **Order Confirmation**: Visual feedback for successful orders

### 4. Advanced Order Types

The system supports multiple order types:
- **Market Orders (MKT)**: Execute immediately at best price
- **Limit Orders (LMT)**: Execute at specified price or better
- **Stop-Loss Market (SL-MKT)**: Trigger market order at stop price
- **Stop-Loss Limit (SL-LMT)**: Trigger limit order at stop price

### 5. Position Tracking

- **Live Positions**: View current open positions
- **P&L Calculation**: Real-time profit/loss updates
- **Position Summary**: Net quantity, average price
- **Product Segregation**: NRML, MIS, CNC positions

### 6. Order Book

- **Order History**: View all placed orders
- **Order Status**: Track order execution status
- **Order Details**: Price, quantity, timestamps
- **Filter & Search**: Find specific orders quickly

### 7. Multi-Leg Strategies

Perfect for implementing:
- **Ratio Spreads**: Buy X lots, Sell Y lots
- **Iron Condors**: Simultaneous call and put spreads
- **Straddles**: ATM call + ATM put
- **Strangles**: OTM call + OTM put
- **Butterflies**: 3-leg options strategies
- **Custom Combinations**: Any multi-leg strategy

## Technical Features

### Backend

1. **FastAPI Framework**
   - High performance async API
   - Automatic API documentation (Swagger)
   - Type safety with Pydantic models
   - WebSocket support

2. **Shoonya Integration**
   - Full order management
   - Position tracking
   - Order book access
   - Secure authentication

3. **Dhan Integration**
   - Real-time market data
   - WebSocket connection
   - Instrument subscription
   - Data caching

4. **WebSocket Server**
   - Broadcast market data to frontend
   - Connection management
   - Automatic reconnection
   - Ping/pong heartbeat

5. **Error Handling**
   - Comprehensive error catching
   - Meaningful error messages
   - Automatic retry logic
   - Logging for debugging

### Frontend

1. **React Architecture**
   - Component-based design
   - State management
   - Hooks for lifecycle
   - Efficient re-rendering

2. **Real-Time Updates**
   - WebSocket integration
   - Automatic data refresh
   - Visual update animations
   - Connection status indicators

3. **User Interface**
   - Professional trading interface
   - Clean, modern design
   - Color-coded buttons
   - Responsive layout

4. **User Experience**
   - Intuitive navigation
   - Quick order placement
   - Visual feedback
   - Error handling

## Trading Features

### Supported Instruments

- **NIFTY**: Nifty 50 Index Options
- **BANKNIFTY**: Bank Nifty Index Options
- **FINNIFTY**: Fin Nifty Index Options
- **MIDCPNIFTY**: Midcap Nifty Index Options
- **Any NSE F&O**: Any options listed on NSE F&O segment

### Product Types

- **NRML (Normal)**: Overnight positions with full margin
- **MIS (Margin Intraday)**: Intraday with reduced margin
- **CNC (Cash and Carry)**: Equity delivery trades

### Order Validity

- **DAY**: Valid for the trading day
- **IOC (Immediate or Cancel)**: Execute immediately or cancel

### Order Remarks

- Add custom remarks to orders
- Track strategy names
- Identify order groups

## Ratio Spread Specific Features

### What is a Ratio Spread?

A ratio spread involves:
- Buying X options at one strike
- Selling Y options at another strike
- Where Y > X (typically 1:2 or 2:3 ratio)

### Implementation

1. **Call Ratio Spread**:
   - Buy 1 lot NIFTY 21000 CE
   - Sell 2 lots NIFTY 21100 CE
   - One-click execution for each leg

2. **Put Ratio Spread**:
   - Buy 1 lot NIFTY 21000 PE
   - Sell 2 lots NIFTY 20900 PE
   - Independent lot quantities

3. **Custom Ratios**:
   - Enter any lot quantity
   - Execute legs independently
   - Build complex strategies

## Performance Features

### Speed

- **Low Latency**: Direct WebSocket connections
- **Fast Execution**: Immediate order placement
- **Real-Time Data**: Sub-second market data updates
- **Efficient Rendering**: Optimized React components

### Scalability

- **Multiple Connections**: Support multiple frontend clients
- **Connection Pooling**: Efficient resource usage
- **Caching**: Reduce API calls with smart caching
- **Load Balancing Ready**: Can be deployed behind load balancer

## Security Features

### Authentication

- Secure login to Shoonya API
- Session token management
- Automatic session renewal
- Logout functionality

### Data Protection

- Environment variable for credentials
- No hardcoded secrets
- HTTPS support (production)
- WSS (WebSocket Secure) support

### Order Validation

- Pre-trade checks
- Parameter validation
- Quantity limits
- Duplicate order prevention

## Monitoring Features

### Connection Status

- WebSocket connection indicator
- Shoonya login status
- Real-time status updates
- Visual status indicators

### Data Source Information

- Display data provider (Dhan)
- Show order executor (Shoonya)
- Connection timestamps
- Subscription count

### Health Checks

- System health endpoint
- Component status
- Connection monitoring
- Error tracking

## Customization Features

### Configurable Parameters

- Strike intervals
- Number of strikes
- Default symbol
- Default expiry
- Default lot size
- Order types
- Product types

### Theming

- Color schemes
- Button styles
- Layout options
- Font choices

### Instrument Selection

- Choose any symbol
- Any expiry date
- Custom spot price
- Multiple underlyings

## Future Enhancements (Roadmap)

### Planned Features

1. **Greeks Display**: Show Delta, Gamma, Theta, Vega
2. **IV (Implied Volatility)**: Display and analyze IV
3. **Option Chain Analysis**: Advanced analytics
4. **Strategy Builder**: Visual strategy creation
5. **Backtesting**: Test strategies on historical data
6. **Alerts**: Price alerts and notifications
7. **Mobile App**: Native iOS/Android app
8. **Advanced Charts**: Integrated charting
9. **Risk Management**: Position limits, stop losses
10. **Multiple Accounts**: Support for multiple trading accounts

### Under Consideration

- Order modification (modify pending orders)
- Bracket orders
- GTT (Good Till Triggered) orders
- Option chain heatmap
- Volatility smile visualization
- Time decay calculator
- Maximum pain calculation
- Put-Call ratio

## Integration Capabilities

### API Integration

- RESTful API for external systems
- WebSocket for real-time feeds
- Webhook support (future)
- Third-party tool integration

### Data Export

- Export order history
- Position reports
- P&L reports
- Trade journals

### Extensibility

- Plugin architecture (future)
- Custom indicators
- Strategy templates
- API for custom frontends

## Compliance & Risk

### Risk Warnings

⚠️ This system places REAL orders with REAL money
⚠️ Always test with small quantities first
⚠️ Understand the risks of option trading
⚠️ Implement proper risk management

### Best Practices

- Start with paper trading
- Use stop losses
- Monitor positions actively
- Diversify strategies
- Never risk more than you can afford to lose

## Support & Documentation

- Comprehensive README
- API documentation
- Configuration guide
- Deployment guide
- Quick start guide
- Video tutorials (future)
- Community forum (future)

---

## Getting Started

To use these features:

1. Complete the setup (see [QUICKSTART.md](QUICKSTART.md))
2. Configure your credentials
3. Start backend and frontend
4. Login to Shoonya
5. Select your instrument
6. Start trading!

For detailed usage instructions, see [README.md](README.md)

