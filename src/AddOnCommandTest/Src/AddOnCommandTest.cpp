#include	"TestCommands.hpp"
#include	"TestCommandUtilities.hpp"

#include	"HTTP/Client/ClientConnection.hpp"
#include	"HTTP/Client/Request.hpp"
#include	"HTTP/Client/Response.hpp"
#include	"StringConversion.hpp"
#include	"Runnable.hpp"
#include	"ThreadedExecutor.hpp"
#include	"JSON/Value.hpp"
#include	"JSON/JDOMWriter.hpp"
#include	"JSON/JDOMParser.hpp"
#include	"MemoryOBinaryChannel.hpp"
#include	"ObjectStateJSONConversion.hpp"

#include	"APIEnvir.h"
#include	"ACAPinc.h"		// also includes APIdefs.h
#include	"APICommon.h"


#define	ADDON_COMMAND_TEST_ADDON_NAME			32000	//'STR#' 32000
#define	ADDON_COMMAND_TEST_MENU_STRINGS			32500	//'STR#' 32500




static void ExecuteJSONRequestTest ()
{
	GS::ObjectState commandRequest, commandResult;
	const GS::UniString requestJSONString = TestCommandUtility::GetRequestJSONString ("CreateColumnCommand", TestCommandUtility::GetCreateColumnCommandParamsString ());
	JSON::ConvertToObjectState (requestJSONString, commandRequest);

	GSErrCode err = ACAPI_Command_ExecuteJSONRequest (commandRequest, commandResult);
	if (err == NoError) {
		const GS::ObjectState* result = commandResult.Get ("result");
		if (result != nullptr) {
			const GS::ObjectState* addOnCommandResponse = result->Get ("addOnCommandResponse");
			if (addOnCommandResponse != nullptr) {
				GS::UniString guidString;
				if (addOnCommandResponse->Get ("guid", guidString)) {
					WriteReport ("# ExecuteJSONRequestTest: column created with uniqueId \"%s\"", guidString.ToCStr ().Get ());
				}
			}
		}
	} else {
		const GS::ObjectState* error = commandResult.Get ("error");
		if (error != nullptr) {
			GS::UniString errorMessage;
			error->Get ("message", errorMessage);
			WriteReport ("# ExecuteJSONRequestTest returned error: \"%s\"", errorMessage.ToCStr ().Get ());
		}
	}
}


// -----------------------------------------------------------------------------
// MenuCommandHandler
//		called to perform the user-asked command
// -----------------------------------------------------------------------------

GSErrCode  MenuCommandHandler (const API_MenuParams *menuParams)
{
	switch (menuParams->menuItemRef.menuResID) {
	case ADDON_COMMAND_TEST_MENU_STRINGS:
		{
			switch (menuParams->menuItemRef.itemIndex) {
				
				case 1: ExecuteJSONRequestTest ();
						break;
			}
			break;
		}
	}

	return NoError;
}		// MenuCommandHandler


// =============================================================================
//
// Required functions
//
// =============================================================================

// -----------------------------------------------------------------------------
// Dependency definitions
// -----------------------------------------------------------------------------

API_AddonType		CheckEnvironment (API_EnvirParams* envir)
{
	RSGetIndString (&envir->addOnInfo.name,        ADDON_COMMAND_TEST_ADDON_NAME, 1, ACAPI_GetOwnResModule ());
	RSGetIndString (&envir->addOnInfo.description, ADDON_COMMAND_TEST_ADDON_NAME, 2, ACAPI_GetOwnResModule ());

	return APIAddon_Preload;
}		// CheckEnvironment


// -----------------------------------------------------------------------------
// Interface definitions
// -----------------------------------------------------------------------------

GSErrCode		RegisterInterface (void)
{
	GSErrCode err = ACAPI_MenuItem_RegisterMenu (ADDON_COMMAND_TEST_MENU_STRINGS, 0, MenuCode_UserDef, MenuFlag_SeparatorBefore | MenuFlag_SeparatorAfter);
	
	DBASSERT (err == NoError);

	return err;
}		// RegisterInterface


// -----------------------------------------------------------------------------
// Initialize
//		called after the Add-On has been loaded into memory
// -----------------------------------------------------------------------------

GSErrCode 	Initialize (void)
{
	GSErrCode err = ACAPI_MenuItem_InstallMenuHandler (ADDON_COMMAND_TEST_MENU_STRINGS, MenuCommandHandler);
	DBASSERT (err == NoError);


	err = ACAPI_AddOnAddOnCommunication_InstallAddOnCommandHandler (GS::NewOwned<CreateColumnCommand> ());
	DBASSERT (err == NoError);

	return err;
}		// Initialize


// -----------------------------------------------------------------------------
// FreeData
//		called when the Add-On is going to be unloaded
// -----------------------------------------------------------------------------

GSErrCode 	FreeData (void)
{
	return NoError;
}		// FreeData
