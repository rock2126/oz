// list of APIS
var oneZeroAPIs = [
	{
	  name: 'v1.22',
	  url: 'OZSpecs/v1.22.json'
	},
	{
	  name: 'v1.19',
	  url: 'OZSpecs/v1.19.json'
	},
	{
	  name: 'v1.18',
	  url: 'OZSpecs/v1.18.json'
	},
	{
	  name: 'v1.17',
	  url: 'OZSpecs/v1.17.json'
	},
	{
	  name: 'v1.16',
	  url: 'OZSpecs/v1.16.json'
	}
];

// RedDoc configuration including CSS module themeing
var redocOptions = {
	hideHostname: true,
	expandResponses: "200",
	noAutoAuth: true,
	theme: {
		colors: {
			primary: {
				main: '#02395B'
			},
			text: {
				primary: '#333333'
			},
			http: {
				get: '#05D305',
				post: '#069EFC',
				put: '#8461BC',
				patch: '#FFDE00',
				delete: '#DC0D24',
			}
		},
		rightPanel: {
			backgroundColor: '#4D4D4D'
		},
		breakpoints: {
			small: '50rem',
			medium: '999999rem',
			large: '999999rem' // Effectively disable large mode. This keeps the RightPanel inline.
		},
		typography: {
			fontFamily: 'Source Sans Pro, sans-serif',
			headings: {
			  fontFamily: 'Source Sans Pro, sans-serif',
			}
		}
	}
}