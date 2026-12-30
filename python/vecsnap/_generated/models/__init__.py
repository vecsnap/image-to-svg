"""Contains all the data models used in inputs/outputs"""

from .clean_options import CleanOptions
from .clean_report import CleanReport
from .clean_report_anchor_points import CleanReportAnchorPoints
from .clean_report_colors_type_0 import CleanReportColorsType0
from .clean_report_file_size import CleanReportFileSize
from .clean_report_steps import CleanReportSteps
from .conversion import Conversion
from .conversion_allowance import ConversionAllowance
from .conversion_options import ConversionOptions
from .conversion_options_line_ends import ConversionOptionsLineEnds
from .conversion_original_size_type_0 import ConversionOriginalSizeType0
from .conversion_result import ConversionResult
from .conversion_status import ConversionStatus
from .create_conversion_body import CreateConversionBody
from .create_conversion_body_clean_options import CreateConversionBodyCleanOptions
from .create_conversion_body_crop import CreateConversionBodyCrop
from .create_conversion_body_options import CreateConversionBodyOptions
from .create_conversion_body_options_line_ends import (
    CreateConversionBodyOptionsLineEnds,
)
from .create_conversion_body_preset import CreateConversionBodyPreset
from .create_conversion_body_tool import CreateConversionBodyTool
from .create_conversion_share_response_200 import CreateConversionShareResponse200
from .create_conversion_share_response_201 import CreateConversionShareResponse201
from .create_conversion_variant_body import CreateConversionVariantBody
from .create_conversion_variant_body_colors import CreateConversionVariantBodyColors
from .create_conversion_variant_response_200 import CreateConversionVariantResponse200
from .create_conversion_variant_response_200_colors import (
    CreateConversionVariantResponse200Colors,
)
from .create_conversion_variant_response_200_edits_item import (
    CreateConversionVariantResponse200EditsItem,
)
from .create_image_conversion_body import CreateImageConversionBody
from .create_image_conversion_body_clean_options import (
    CreateImageConversionBodyCleanOptions,
)
from .create_image_conversion_body_crop import CreateImageConversionBodyCrop
from .create_image_conversion_body_crop_shown import CreateImageConversionBodyCropShown
from .create_image_conversion_body_options import CreateImageConversionBodyOptions
from .create_image_conversion_body_options_line_ends import (
    CreateImageConversionBodyOptionsLineEnds,
)
from .create_image_conversion_body_preset import CreateImageConversionBodyPreset
from .create_image_conversion_body_tool import CreateImageConversionBodyTool
from .create_palette_body import CreatePaletteBody
from .create_upload_body import CreateUploadBody
from .create_upload_body_content_type import CreateUploadBodyContentType
from .create_upload_response_200 import CreateUploadResponse200
from .created_conversion import CreatedConversion
from .created_conversion_allowance import CreatedConversionAllowance
from .created_conversion_original_size_type_0 import CreatedConversionOriginalSizeType0
from .created_conversion_status import CreatedConversionStatus
from .credit_history_entry import CreditHistoryEntry
from .credit_history_entry_kind import CreditHistoryEntryKind
from .credit_history_entry_pocket import CreditHistoryEntryPocket
from .credit_history_entry_subject_type_0 import CreditHistoryEntrySubjectType0
from .crop import Crop
from .delete_conversion_response_200 import DeleteConversionResponse200
from .delete_conversion_response_200_deleted import DeleteConversionResponse200Deleted
from .delete_images_body import DeleteImagesBody
from .delete_images_response_200 import DeleteImagesResponse200
from .delete_images_response_200_outcomes_item import (
    DeleteImagesResponse200OutcomesItem,
)
from .delete_images_response_200_outcomes_item_outcome import (
    DeleteImagesResponse200OutcomesItemOutcome,
)
from .delete_palette_response_200 import DeletePaletteResponse200
from .download_conversion_as import DownloadConversionAs
from .download_conversion_file import DownloadConversionFile
from .download_conversion_plate import DownloadConversionPlate
from .download_conversion_response_200 import DownloadConversionResponse200
from .download_conversion_retrace import DownloadConversionRetrace
from .download_conversion_size import DownloadConversionSize
from .download_conversion_units import DownloadConversionUnits
from .edge_color import EdgeColor
from .erase_image_response_200 import EraseImageResponse200
from .erase_images_body import EraseImagesBody
from .erase_images_response_200 import EraseImagesResponse200
from .erase_images_response_200_outcomes_item import EraseImagesResponse200OutcomesItem
from .erase_images_response_200_outcomes_item_outcome import (
    EraseImagesResponse200OutcomesItemOutcome,
)
from .error import Error
from .error_error import ErrorError
from .failure import Failure
from .failure_reasons_type_0 import FailureReasonsType0
from .format_ import Format
from .format_background_type_0 import FormatBackgroundType0
from .format_profile import FormatProfile
from .get_conversion_anchors_response_200 import GetConversionAnchorsResponse200
from .get_conversion_anchors_response_200_anchors_item import (
    GetConversionAnchorsResponse200AnchorsItem,
)
from .get_conversion_anchors_response_200_anchors_item_segment_type_0 import (
    GetConversionAnchorsResponse200AnchorsItemSegmentType0,
)
from .get_conversion_cut_line_response_200 import GetConversionCutLineResponse200
from .get_conversion_facts_response_200 import GetConversionFactsResponse200
from .get_conversion_facts_response_200_colors_item import (
    GetConversionFactsResponse200ColorsItem,
)
from .get_conversion_facts_response_200_colors_item_roles_item import (
    GetConversionFactsResponse200ColorsItemRolesItem,
)
from .get_conversion_facts_response_200_lane_type_0 import (
    GetConversionFactsResponse200LaneType0,
)
from .get_conversion_facts_response_200_plot_type_0 import (
    GetConversionFactsResponse200PlotType0,
)
from .get_conversion_facts_response_200_summary import (
    GetConversionFactsResponse200Summary,
)
from .get_conversion_feedback_response_200 import GetConversionFeedbackResponse200
from .get_conversion_feedback_response_200_verdict_type_0 import (
    GetConversionFeedbackResponse200VerdictType0,
)
from .get_conversion_feedback_response_200_verdict_type_0_named_item import (
    GetConversionFeedbackResponse200VerdictType0NamedItem,
)
from .get_conversion_feedback_response_200_verdict_type_0_reasons_item import (
    GetConversionFeedbackResponse200VerdictType0ReasonsItem,
)
from .get_conversion_feedback_response_200_verdict_type_0_vote import (
    GetConversionFeedbackResponse200VerdictType0Vote,
)
from .get_conversion_machines_response_200 import GetConversionMachinesResponse200
from .get_conversion_machines_response_200_once_type_0 import (
    GetConversionMachinesResponse200OnceType0,
)
from .get_conversion_machines_response_200_pen_type_0 import (
    GetConversionMachinesResponse200PenType0,
)
from .get_conversion_paints_response_200 import GetConversionPaintsResponse200
from .get_conversion_paints_response_200_paints_item import (
    GetConversionPaintsResponse200PaintsItem,
)
from .get_conversion_palette_response_200_type_0 import (
    GetConversionPaletteResponse200Type0,
)
from .get_conversion_palette_response_200_type_0_counts_item_type_0 import (
    GetConversionPaletteResponse200Type0CountsItemType0,
)
from .get_conversion_palette_response_200_type_0_counts_item_type_0_mapping import (
    GetConversionPaletteResponse200Type0CountsItemType0Mapping,
)
from .get_conversion_palette_response_200_type_0_counts_item_type_1 import (
    GetConversionPaletteResponse200Type0CountsItemType1,
)
from .get_conversion_palette_response_200_type_1 import (
    GetConversionPaletteResponse200Type1,
)
from .get_conversion_palette_response_200_type_1_mapping import (
    GetConversionPaletteResponse200Type1Mapping,
)
from .get_conversion_shapes_response_200 import GetConversionShapesResponse200
from .get_conversion_shapes_response_200_alike_item import (
    GetConversionShapesResponse200AlikeItem,
)
from .get_conversion_shapes_response_200_alike_item_colors import (
    GetConversionShapesResponse200AlikeItemColors,
)
from .get_conversion_shapes_response_200_rows_item import (
    GetConversionShapesResponse200RowsItem,
)
from .get_conversion_share_response_200 import GetConversionShareResponse200
from .get_conversion_share_response_200_share_type_0 import (
    GetConversionShareResponse200ShareType0,
)
from .get_conversion_size_of import GetConversionSizeOf
from .get_conversion_size_response_200 import GetConversionSizeResponse200
from .get_conversion_size_response_200_dropped_type_0 import (
    GetConversionSizeResponse200DroppedType0,
)
from .get_conversion_size_response_200_kept_type_0 import (
    GetConversionSizeResponse200KeptType0,
)
from .get_conversion_size_response_200_none_type_0 import (
    GetConversionSizeResponse200NoneType0,
)
from .get_conversion_stencil_response_200 import GetConversionStencilResponse200
from .get_conversion_stencil_response_200_file import (
    GetConversionStencilResponse200File,
)
from .get_conversion_stencil_response_200_ink import GetConversionStencilResponse200Ink
from .get_conversion_stencil_response_200_sheet import (
    GetConversionStencilResponse200Sheet,
)
from .get_conversion_stencil_response_200_sheets_item import (
    GetConversionStencilResponse200SheetsItem,
)
from .get_conversion_stencil_response_200_sheets_item_at import (
    GetConversionStencilResponse200SheetsItemAt,
)
from .get_conversion_tile_batch_body import GetConversionTileBatchBody
from .get_conversion_tile_batch_body_asks_item import GetConversionTileBatchBodyAsksItem
from .get_conversion_tile_batch_response_200 import GetConversionTileBatchResponse200
from .get_conversion_tile_batch_response_200_asks_item import (
    GetConversionTileBatchResponse200AsksItem,
)
from .get_conversion_tile_batch_response_200_asks_item_tiles_item import (
    GetConversionTileBatchResponse200AsksItemTilesItem,
)
from .get_conversion_tiles_body import GetConversionTilesBody
from .get_conversion_tiles_response_200 import GetConversionTilesResponse200
from .get_conversion_tiles_response_200_tiles_item import (
    GetConversionTilesResponse200TilesItem,
)
from .get_credits_response_200 import GetCreditsResponse200
from .get_credits_response_200_tier import GetCreditsResponse200Tier
from .get_identity_response_200 import GetIdentityResponse200
from .get_limits_response_200 import GetLimitsResponse200
from .image import Image
from .image_detail import ImageDetail
from .image_detail_state import ImageDetailState
from .image_list import ImageList
from .image_state import ImageState
from .image_version import ImageVersion
from .image_version_allowance import ImageVersionAllowance
from .image_version_original_size_type_0 import ImageVersionOriginalSizeType0
from .image_version_status import ImageVersionStatus
from .library_counts import LibraryCounts
from .lift_conversion_shape_response_200 import LiftConversionShapeResponse200
from .link import Link
from .list_conversion_variants_response_200 import ListConversionVariantsResponse200
from .list_conversion_variants_response_200_data_item import (
    ListConversionVariantsResponse200DataItem,
)
from .list_conversion_variants_response_200_data_item_colors import (
    ListConversionVariantsResponse200DataItemColors,
)
from .list_conversion_variants_response_200_data_item_edits_item import (
    ListConversionVariantsResponse200DataItemEditsItem,
)
from .list_conversions_live import ListConversionsLive
from .list_conversions_response_200 import ListConversionsResponse200
from .list_credit_history_response_200 import ListCreditHistoryResponse200
from .list_images_deleted import ListImagesDeleted
from .list_images_filter import ListImagesFilter
from .list_images_sort import ListImagesSort
from .list_palettes_response_200 import ListPalettesResponse200
from .list_upload_pages_response_200 import ListUploadPagesResponse200
from .list_upload_pages_response_200_pages_item import (
    ListUploadPagesResponse200PagesItem,
)
from .opened_conversion import OpenedConversion
from .opened_conversion_allowance import OpenedConversionAllowance
from .opened_conversion_original_size_type_0 import OpenedConversionOriginalSizeType0
from .opened_conversion_pictures import OpenedConversionPictures
from .opened_conversion_status import OpenedConversionStatus
from .original_facts import OriginalFacts
from .palette import Palette
from .picture import Picture
from .picture_of import PictureOf
from .preview_conversion_layer import PreviewConversionLayer
from .preview_conversion_response_200 import PreviewConversionResponse200
from .preview_conversion_response_200_plot import PreviewConversionResponse200Plot
from .put_conversion_feedback_body import PutConversionFeedbackBody
from .put_conversion_feedback_body_reasons_item import (
    PutConversionFeedbackBodyReasonsItem,
)
from .put_conversion_feedback_body_vote import PutConversionFeedbackBodyVote
from .put_conversion_feedback_response_200 import PutConversionFeedbackResponse200
from .put_conversion_feedback_response_200_credit_back import (
    PutConversionFeedbackResponse200CreditBack,
)
from .put_conversion_feedback_response_200_credits_back import (
    PutConversionFeedbackResponse200CreditsBack,
)
from .put_conversion_feedback_response_200_verdict import (
    PutConversionFeedbackResponse200Verdict,
)
from .put_conversion_feedback_response_200_verdict_named_item import (
    PutConversionFeedbackResponse200VerdictNamedItem,
)
from .put_conversion_feedback_response_200_verdict_reasons_item import (
    PutConversionFeedbackResponse200VerdictReasonsItem,
)
from .put_conversion_feedback_response_200_verdict_vote import (
    PutConversionFeedbackResponse200VerdictVote,
)
from .rename_image_body import RenameImageBody
from .restore_images_body import RestoreImagesBody
from .restore_images_response_200 import RestoreImagesResponse200
from .restore_images_response_200_outcomes_item import (
    RestoreImagesResponse200OutcomesItem,
)
from .restore_images_response_200_outcomes_item_outcome import (
    RestoreImagesResponse200OutcomesItemOutcome,
)
from .tool import Tool
from .try_conversion_edits_response_200 import TryConversionEditsResponse200
from .unlock_conversion_response_200 import UnlockConversionResponse200
from .unlock_images_body import UnlockImagesBody
from .unlock_images_response_200 import UnlockImagesResponse200
from .update_conversion_share_body import UpdateConversionShareBody
from .update_conversion_share_response_200 import UpdateConversionShareResponse200
from .update_palette_body import UpdatePaletteBody
from .vectorize_files_body import VectorizeFilesBody
from .vectorize_files_body_options import VectorizeFilesBodyOptions
from .vectorize_files_body_options_line_ends import VectorizeFilesBodyOptionsLineEnds
from .vectorize_files_body_preset import VectorizeFilesBodyPreset
from .vectorize_json_body import VectorizeJsonBody
from .vectorize_json_body_options import VectorizeJsonBodyOptions
from .vectorize_json_body_options_line_ends import VectorizeJsonBodyOptionsLineEnds
from .vectorize_json_body_preset import VectorizeJsonBodyPreset
from .vectorized import Vectorized
from .vectorized_allowance import VectorizedAllowance
from .vectorized_files import VectorizedFiles
from .vectorized_original_size_type_0 import VectorizedOriginalSizeType0
from .vectorized_status import VectorizedStatus
from .webhook_event import WebhookEvent
from .webhook_event_type import WebhookEventType

__all__ = (
    "CleanOptions",
    "CleanReport",
    "CleanReportAnchorPoints",
    "CleanReportColorsType0",
    "CleanReportFileSize",
    "CleanReportSteps",
    "Conversion",
    "ConversionAllowance",
    "ConversionOptions",
    "ConversionOptionsLineEnds",
    "ConversionOriginalSizeType0",
    "ConversionResult",
    "ConversionStatus",
    "CreateConversionBody",
    "CreateConversionBodyCleanOptions",
    "CreateConversionBodyCrop",
    "CreateConversionBodyOptions",
    "CreateConversionBodyOptionsLineEnds",
    "CreateConversionBodyPreset",
    "CreateConversionBodyTool",
    "CreateConversionShareResponse200",
    "CreateConversionShareResponse201",
    "CreateConversionVariantBody",
    "CreateConversionVariantBodyColors",
    "CreateConversionVariantResponse200",
    "CreateConversionVariantResponse200Colors",
    "CreateConversionVariantResponse200EditsItem",
    "CreateImageConversionBody",
    "CreateImageConversionBodyCleanOptions",
    "CreateImageConversionBodyCrop",
    "CreateImageConversionBodyCropShown",
    "CreateImageConversionBodyOptions",
    "CreateImageConversionBodyOptionsLineEnds",
    "CreateImageConversionBodyPreset",
    "CreateImageConversionBodyTool",
    "CreatePaletteBody",
    "CreateUploadBody",
    "CreateUploadBodyContentType",
    "CreateUploadResponse200",
    "CreatedConversion",
    "CreatedConversionAllowance",
    "CreatedConversionOriginalSizeType0",
    "CreatedConversionStatus",
    "CreditHistoryEntry",
    "CreditHistoryEntryKind",
    "CreditHistoryEntryPocket",
    "CreditHistoryEntrySubjectType0",
    "Crop",
    "DeleteConversionResponse200",
    "DeleteConversionResponse200Deleted",
    "DeleteImagesBody",
    "DeleteImagesResponse200",
    "DeleteImagesResponse200OutcomesItem",
    "DeleteImagesResponse200OutcomesItemOutcome",
    "DeletePaletteResponse200",
    "DownloadConversionAs",
    "DownloadConversionFile",
    "DownloadConversionPlate",
    "DownloadConversionResponse200",
    "DownloadConversionRetrace",
    "DownloadConversionSize",
    "DownloadConversionUnits",
    "EdgeColor",
    "EraseImageResponse200",
    "EraseImagesBody",
    "EraseImagesResponse200",
    "EraseImagesResponse200OutcomesItem",
    "EraseImagesResponse200OutcomesItemOutcome",
    "Error",
    "ErrorError",
    "Failure",
    "FailureReasonsType0",
    "Format",
    "FormatBackgroundType0",
    "FormatProfile",
    "GetConversionAnchorsResponse200",
    "GetConversionAnchorsResponse200AnchorsItem",
    "GetConversionAnchorsResponse200AnchorsItemSegmentType0",
    "GetConversionCutLineResponse200",
    "GetConversionFactsResponse200",
    "GetConversionFactsResponse200ColorsItem",
    "GetConversionFactsResponse200ColorsItemRolesItem",
    "GetConversionFactsResponse200LaneType0",
    "GetConversionFactsResponse200PlotType0",
    "GetConversionFactsResponse200Summary",
    "GetConversionFeedbackResponse200",
    "GetConversionFeedbackResponse200VerdictType0",
    "GetConversionFeedbackResponse200VerdictType0NamedItem",
    "GetConversionFeedbackResponse200VerdictType0ReasonsItem",
    "GetConversionFeedbackResponse200VerdictType0Vote",
    "GetConversionMachinesResponse200",
    "GetConversionMachinesResponse200OnceType0",
    "GetConversionMachinesResponse200PenType0",
    "GetConversionPaintsResponse200",
    "GetConversionPaintsResponse200PaintsItem",
    "GetConversionPaletteResponse200Type0",
    "GetConversionPaletteResponse200Type0CountsItemType0",
    "GetConversionPaletteResponse200Type0CountsItemType0Mapping",
    "GetConversionPaletteResponse200Type0CountsItemType1",
    "GetConversionPaletteResponse200Type1",
    "GetConversionPaletteResponse200Type1Mapping",
    "GetConversionShapesResponse200",
    "GetConversionShapesResponse200AlikeItem",
    "GetConversionShapesResponse200AlikeItemColors",
    "GetConversionShapesResponse200RowsItem",
    "GetConversionShareResponse200",
    "GetConversionShareResponse200ShareType0",
    "GetConversionSizeOf",
    "GetConversionSizeResponse200",
    "GetConversionSizeResponse200DroppedType0",
    "GetConversionSizeResponse200KeptType0",
    "GetConversionSizeResponse200NoneType0",
    "GetConversionStencilResponse200",
    "GetConversionStencilResponse200File",
    "GetConversionStencilResponse200Ink",
    "GetConversionStencilResponse200Sheet",
    "GetConversionStencilResponse200SheetsItem",
    "GetConversionStencilResponse200SheetsItemAt",
    "GetConversionTileBatchBody",
    "GetConversionTileBatchBodyAsksItem",
    "GetConversionTileBatchResponse200",
    "GetConversionTileBatchResponse200AsksItem",
    "GetConversionTileBatchResponse200AsksItemTilesItem",
    "GetConversionTilesBody",
    "GetConversionTilesResponse200",
    "GetConversionTilesResponse200TilesItem",
    "GetCreditsResponse200",
    "GetCreditsResponse200Tier",
    "GetIdentityResponse200",
    "GetLimitsResponse200",
    "Image",
    "ImageDetail",
    "ImageDetailState",
    "ImageList",
    "ImageState",
    "ImageVersion",
    "ImageVersionAllowance",
    "ImageVersionOriginalSizeType0",
    "ImageVersionStatus",
    "LibraryCounts",
    "LiftConversionShapeResponse200",
    "Link",
    "ListConversionVariantsResponse200",
    "ListConversionVariantsResponse200DataItem",
    "ListConversionVariantsResponse200DataItemColors",
    "ListConversionVariantsResponse200DataItemEditsItem",
    "ListConversionsLive",
    "ListConversionsResponse200",
    "ListCreditHistoryResponse200",
    "ListImagesDeleted",
    "ListImagesFilter",
    "ListImagesSort",
    "ListPalettesResponse200",
    "ListUploadPagesResponse200",
    "ListUploadPagesResponse200PagesItem",
    "OpenedConversion",
    "OpenedConversionAllowance",
    "OpenedConversionOriginalSizeType0",
    "OpenedConversionPictures",
    "OpenedConversionStatus",
    "OriginalFacts",
    "Palette",
    "Picture",
    "PictureOf",
    "PreviewConversionLayer",
    "PreviewConversionResponse200",
    "PreviewConversionResponse200Plot",
    "PutConversionFeedbackBody",
    "PutConversionFeedbackBodyReasonsItem",
    "PutConversionFeedbackBodyVote",
    "PutConversionFeedbackResponse200",
    "PutConversionFeedbackResponse200CreditBack",
    "PutConversionFeedbackResponse200CreditsBack",
    "PutConversionFeedbackResponse200Verdict",
    "PutConversionFeedbackResponse200VerdictNamedItem",
    "PutConversionFeedbackResponse200VerdictReasonsItem",
    "PutConversionFeedbackResponse200VerdictVote",
    "RenameImageBody",
    "RestoreImagesBody",
    "RestoreImagesResponse200",
    "RestoreImagesResponse200OutcomesItem",
    "RestoreImagesResponse200OutcomesItemOutcome",
    "Tool",
    "TryConversionEditsResponse200",
    "UnlockConversionResponse200",
    "UnlockImagesBody",
    "UnlockImagesResponse200",
    "UpdateConversionShareBody",
    "UpdateConversionShareResponse200",
    "UpdatePaletteBody",
    "VectorizeFilesBody",
    "VectorizeFilesBodyOptions",
    "VectorizeFilesBodyOptionsLineEnds",
    "VectorizeFilesBodyPreset",
    "VectorizeJsonBody",
    "VectorizeJsonBodyOptions",
    "VectorizeJsonBodyOptionsLineEnds",
    "VectorizeJsonBodyPreset",
    "Vectorized",
    "VectorizedAllowance",
    "VectorizedFiles",
    "VectorizedOriginalSizeType0",
    "VectorizedStatus",
    "WebhookEvent",
    "WebhookEventType",
)
