// Sample API configuration - Replace with your actual API key
// go to osdatahub.os.uk, create an API project, and include the OS Vector Tiles API  **AND** NGD Tiles API. Grab the key from the resulting project 
const config = {
    apiKey: 'YOUR_OS_DATA_HUB_API_KEY_HERE'
};

if (typeof module !== 'undefined' && module.exports) {
    module.exports = config;
} else if (typeof window !== 'undefined') {
    window.config = config;
}
